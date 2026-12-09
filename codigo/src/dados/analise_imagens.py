"""Diagnóstico das IMAGENS (arquivos) do dataset Parasito Bank
(pontos 2.1 e 2.2 do plano; bloco "análise geral" da ficha: imagens corrompidas,
baixa qualidade, imagens pós-limpeza, formatos e dimensões).

Diferente dos módulos que leem só o dict, este ABRE os arquivos de imagem
(Pillow). Cada imagem é aberta UMA vez; todas as medidas saem dessa passada.

Entrada
    padrao   : saída de normalize_coco.normalize_coco (só 'images' é usado).
    arquivos : saída de normalize_coco.extract_file_names, {id: file_name}, com os
               mesmos ids de 'padrao'.
    diretorio: pasta onde estão os arquivos (opcional). Nomes que saiam dela
               ('..', caminho absoluto) são tratados como sem arquivo.

Saída de diagnostico_imagens(): dois fragmentos para lugares DIFERENTES do json
final; o orquestrador decide onde cada um entra:

    {
      'imagens':   {...},   # vai para o json de imagens (json4)
      'exclusoes': {'imagens': {'imagens excluidas': [ids]}},   # vai para o json
    }                       # de exclusões, como a SEGUNDA chave (a primeira é
                            # 'classes_excluidas', de diagnostico.py)

Conteúdo de 'imagens':

    'número de imagens de baixa qualidade'          : int | 'a definir'
    'lista_imagens_baixa_qualidade'                 : [ids] | 'a definir'
    'número de imagens corrompidas'                 : int
    'lista_imagens_corrompidas'                     : [ids]
    'número de imagens sem arquivo'                 : int      (acréscimo)
    'lista_imagens_sem_arquivo'                     : [ids]    (acréscimo)
    'número de imagens com dimensões divergentes do json' : int      (acréscimo)
    'lista_imagens_dimensões_divergentes'           : [ids]    (acréscimo)
    'número de imagens pós limpeza'                 : int
    'formatos de arquivos encontrados'              : ['JPEG', ...]
    'modos de cor encontrados'                      : ['RGB', ...]   (acréscimo)
    'dimensões encontradas'                         : ['2168x2035', ...]
    'faixa de dimensões'                            : {largura/altura mínima/máxima}  (acréscimo)

Por que os acréscimos
- Sem arquivo: imagem que consta no json mas não existe no disco não é "corrompida"
  nem "boa"; sem esse campo ela sumiria do relatório (ou, pior, um diretório errado
  pareceria um dataset todo corrompido). Atenção: como imagem sem arquivo é excluída,
  um diretório errado exclui o dataset inteiro; se NENHUM arquivo for encontrado, o
  módulo registra um ERRO no log (e um aviso quando só alguns faltam).
- Dimensões divergentes: se o arquivo tem tamanho diferente do declarado no json, as
  caixas (bbox) e a escala em fração da imagem ficam erradas, sem nenhum erro visível.
- Modos de cor: imagens em tons de cinza ou CMYK quebram pipelines de treino.
- Faixa de dimensões: com milhares de imagens a lista de dimensões é longa; a faixa é
  o que se lê de relance (decide o redimensionamento, 3.x).

Baixa qualidade = PLUGIN (conceito definido externamente via critérios)
- Um critério é uma função  criterio(medidas, imagem) -> bool  ou  'sim'/'não'.
    medidas : dict com:
        id                  : int       # ID sequencial da imagem (1, 2, 3...)
        caminho             : str       # Caminho absoluto do arquivo
        formato             : str       # Formato real do arquivo (ex: 'JPEG', 'PNG', 'TIFF')
        modo                : str       # Modo de cor Pillow (ex: 'RGB', 'L', 'CMYK', 'RGBA')
        largura             : int       # Largura em pixels
        altura              : int       # Altura em pixels
        tamanho_bytes       : int       # Tamanho do arquivo em bytes
        exif_orientation    : int|None  # Tag EXIF Orientation (1-8) se presente
        exif_datetime       : str|None  # Tag EXIF DateTimeOriginal se presente
              (uma cópia; alterá-lo não afeta nada).
    imagem  : PIL.Image.Image já decodificada (load() chamado), pronta para
              processamento de pixel (filtros, estatísticas, ML, etc).
- Dois pontos de injeção (não exclusivos, prioridade: parâmetro > global):
    1. Registro global:   LOW_QUALITY_CRITERIA = (('nome', funcao), ...)
    2. Parâmetro runtime: diagnose_images(..., low_quality_criteria=[('nome', funcao)])
- Enquanto não houver critério, número e lista de baixa qualidade saem 'a definir'
  (e não 0 / []), para ninguém ler "nenhuma imagem de baixa qualidade".
- Um critério que lance exceção ou devolva outro valor interrompe a execução com
  erro claro: é defeito do critério, não deve ser silenciado.

Decisões de projeto
- Corrompida = o arquivo existe mas não abre ou não decodifica por completo (a
  decodificação total detecta arquivo truncado; a checagem estrita é forçada mesmo que
  outro código tenha ligado LOAD_TRUNCATED_IMAGES). Os motivos ficam em cada registro.
- Excluída = atende a algum critério de CRITERIOS_EXCLUSAO_IMAGEM: corrompida, sem
  arquivo ou baixa qualidade. Dimensão divergente é só relatada (decisão de 2.5).
- Formatos, modos e dimensões vêm só das imagens que decodificaram (status ok); o
  formato é o REAL (lido do conteúdo), não a extensão do nome.
- O acesso a disco fica só em _inspecionar_todas; todo o resto trabalha sobre os
  registros em memória (fácil de testar, trocar ou paralelizar depois).
- O módulo não importa nenhum outro módulo do projeto.

Limitações: o tamanho é o do arquivo, sem aplicar rotação EXIF; "corrompida" não pega
dano que o decodificador aceita (pixels errados em arquivo completo); processa as
imagens em sequência (alguns minutos para ~11 mil imagens grandes).
"""

import contextlib
import logging
import os
from typing import Any, Callable, Dict, Iterable, Iterator, List, Optional, Tuple, Union

from PIL import Image, ImageFile
from PIL.Image import Image as PILImage

logger = logging.getLogger(__name__)

# Estados de cada imagem -------------------------------------------------------
IMAGE_STATUS_OK = 'ok'
IMAGE_STATUS_CORRUPTED = 'corrompida'
IMAGE_STATUS_MISSING = 'sem_arquivo'

TO_BE_DEFINED = 'a definir'

# Nomes das seções devolvidas por diagnostico_imagens ----------------------------
SECTION_IMAGES = 'imagens'
SECTION_EXCLUSIONS = 'exclusoes'

# Chaves do fragmento de exclusões -----------------------------------------------
EXCLUSION_KEY_IMAGES = 'imagens'
EXCLUSION_KEY_EXCLUDED_IMAGES = 'imagens excluidas'

# Chaves do json de imagens ------------------------------------------------------
KEY_NUM_LOW_QUALITY = 'número de imagens de baixa qualidade'
KEY_LIST_LOW_QUALITY = 'lista_imagens_baixa_qualidade'
KEY_NUM_CORRUPTED = 'número de imagens corrompidas'
KEY_LIST_CORRUPTED = 'lista_imagens_corrompidas'
KEY_NUM_MISSING = 'número de imagens sem arquivo'
KEY_LIST_MISSING = 'lista_imagens_sem_arquivo'
KEY_NUM_MISMATCHED = 'número de imagens com dimensões divergentes do json'
KEY_LIST_MISMATCHED = 'lista_imagens_dimensões_divergentes'
KEY_POST_CLEANUP_COUNT = 'número de imagens pós limpeza'
KEY_FORMATS_FOUND = 'formatos de arquivos encontrados'
KEY_COLOR_MODES_FOUND = 'modos de cor encontrados'
KEY_DIMENSIONS_FOUND = 'dimensões encontradas'
KEY_DIMENSION_RANGE = 'faixa de dimensões'
RANGE_MIN_WIDTH = 'largura mínima'
RANGE_MAX_WIDTH = 'largura máxima'
RANGE_MIN_HEIGHT = 'altura mínima'
RANGE_MAX_HEIGHT = 'altura máxima'

# Tipo de um critério de baixa qualidade: (medidas, imagem) -> bool | 'sim' | 'não'
# medidas: Dict com metadados da imagem (ver docstring do módulo)
# imagem: PILImage já decodificada (load() chamado)
QualityCriterion = Callable[[Dict[str, Any], PILImage], Union[bool, str]]

# Registro dos critérios de baixa qualidade: (nome, função). VAZIO de propósito:
# o conceito de baixa qualidade é definido externamente via plugin.
# Exemplo de uso:
#   from analise_imagens import LOW_QUALITY_CRITERIA
#   LOW_QUALITY_CRITERIA = (('resolução baixa', lambda m, img: m['largura'] < 640),)
# Ou via parâmetro (prioridade sobre o global):
#   diagnose_images(..., low_quality_criteria=[('nome', funcao)])
LOW_QUALITY_CRITERIA: Tuple[Tuple[str, QualityCriterion], ...] = ()


# ===========================================================================
# Seção 1 — Acesso a disco (único lugar que abre arquivos)
# ===========================================================================

def _resolve_image_path(images_dir: Any, file_name: Any) -> Optional[str]:
    """Caminho do arquivo, ou None se não houver nome ou se ele sair do diretório.

    O 'file_name' vem de um json de terceiros: com diretório definido, nomes como
    '../x.jpg' ou '/etc/x' não são seguidos. (abspath normaliza sem resolver links
    simbólicos, para não rejeitar diretórios que são atalhos para outro disco.)
    """
    if not isinstance(file_name, str) or not file_name:
        return None
    if images_dir is None:
        return file_name

    base_dir = os.path.abspath(os.fspath(images_dir))
    resolved_path = os.path.abspath(os.path.join(base_dir, file_name))
    try:
        is_inside = os.path.commonpath([base_dir, resolved_path]) == base_dir
    except ValueError:      # unidades diferentes (Windows)
        is_inside = False

    if not is_inside:
        logger.warning('Arquivo fora do diretório de imagens, ignorado: %r', file_name)
        return None
    return resolved_path


@contextlib.contextmanager
def _strict_image_decoding() -> Iterator[None]:
    """Garante que arquivo truncado dê erro, mesmo se outro código ligou LOAD_TRUNCATED_IMAGES."""
    previous_setting = ImageFile.LOAD_TRUNCATED_IMAGES
    ImageFile.LOAD_TRUNCATED_IMAGES = False
    try:
        yield
    finally:
        ImageFile.LOAD_TRUNCATED_IMAGES = previous_setting


def _coerce_criterion_result(raw_result: Any, criterion_name: str) -> bool:
    """Aceita True/False ou 'sim'/'não' (qualquer caixa, com ou sem acento)."""
    if isinstance(raw_result, bool):
        return raw_result
    if isinstance(raw_result, str):
        normalized_text = raw_result.strip().lower()
        if normalized_text == 'sim':
            return True
        if normalized_text in ('não', 'nao'):
            return False

    raise ValueError(
        f"O critério de baixa qualidade '{criterion_name}' devolveu {raw_result!r}; "
        "esperado True/False ou 'sim'/'não'."
    )


def _extract_exif_data(pil_image: PILImage) -> Dict[str, Any]:
    """Extrai dados EXIF relevantes da imagem (orientation, datetime). Retorna dict vazio se não houver."""
    exif_data: Dict[str, Any] = {}
    try:
        exif = pil_image.getexif()
        if exif:
            # Orientation tag (274): 1=normal, 3=180°, 6=90° CW, 8=90° CCW, etc.
            orientation = exif.get(274)
            if orientation is not None:
                exif_data['exif_orientation'] = orientation
            # DateTimeOriginal tag (36867)
            datetime_original = exif.get(36867)
            if datetime_original is not None:
                exif_data['exif_datetime'] = str(datetime_original)
    except Exception:
        # Silencioso: EXIF é opcional, não deve quebrar o diagnóstico
        pass
    return exif_data


def _evaluate_low_quality(
    image_id: Any,
    image_path: str,
    record: Dict[str, Any],
    pil_image: PILImage,
    criteria: Iterable[Tuple[str, QualityCriterion]],
) -> List[str]:
    """Nomes dos critérios que consideram a imagem de baixa qualidade."""
    measurements = {
        'id': image_id,
        'caminho': image_path,
        'formato': record['formato'],
        'modo': record['modo'],
        'largura': record['largura'],
        'altura': record['altura'],
        'tamanho_bytes': record['tamanho_bytes'],
    }
    # Adiciona EXIF se disponível (não sobrescreve chaves existentes)
    measurements.update(_extract_exif_data(pil_image))

    return [
        criterion_name
        for criterion_name, criterion_fn in criteria
        if _coerce_criterion_result(criterion_fn(dict(measurements), pil_image), criterion_name)
    ]


def _inspect_image_file(
    image_id: Any,
    image_path: Optional[str],
    criteria: Iterable[Tuple[str, QualityCriterion]],
) -> Dict[str, Any]:
    """Abre UMA imagem e devolve o seu registro (estado, medidas, erro e critérios que a reprovaram)."""
    record: Dict[str, Any] = {
        'status': IMAGE_STATUS_MISSING,
        'formato': None,
        'modo': None,
        'largura': None,
        'altura': None,
        'tamanho_bytes': None,
        'erro': None,
        'baixa_qualidade': [],
    }
    if image_path is None or not os.path.isfile(image_path):
        return record

    pil_image = None
    try:
        record['tamanho_bytes'] = os.path.getsize(image_path)
        with _strict_image_decoding():
            pil_image = Image.open(image_path)
            record.update(
                formato=pil_image.format,
                modo=pil_image.mode,
                largura=pil_image.width,
                altura=pil_image.height,
            )
            pil_image.load()        # decodifica tudo: acusa arquivo truncado ou danificado
    except Exception as exc:        # o Pillow lança vários tipos de erro; qualquer um = não abre
        record.update(status=IMAGE_STATUS_CORRUPTED, erro=f'{type(exc).__name__}: {exc}')
        if pil_image is not None:
            pil_image.close()
        return record

    # Os critérios rodam FORA do try acima: um defeito neles não vira "imagem corrompida".
    try:
        record['status'] = IMAGE_STATUS_OK
        record['baixa_qualidade'] = _evaluate_low_quality(
            image_id, image_path, record, pil_image, criteria
        )
    finally:
        pil_image.close()

    return record


def _inspect_all_images(
    normalized_data: Dict[str, Any],
    file_names_by_id: Dict[Any, Any],
    images_dir: Any,
    criteria: Iterable[Tuple[str, QualityCriterion]],
) -> Dict[Any, Dict[str, Any]]:
    """{id: registro} de todas as imagens de 'images' (uma abertura por imagem)."""
    records: Dict[Any, Dict[str, Any]] = {}
    for image_id in normalized_data['images']:
        resolved_path = _resolve_image_path(images_dir, file_names_by_id.get(image_id))
        records[image_id] = _inspect_image_file(image_id, resolved_path, criteria)

    missing_count = sum(1 for record in records.values() if record['status'] == IMAGE_STATUS_MISSING)
    if missing_count:
        # Nenhum arquivo encontrado quase sempre é diretório errado, e nesse caso TODAS as
        # imagens seriam excluídas: sobe para erro para não passar despercebido.
        log_level = logging.ERROR if missing_count == len(records) else logging.WARNING
        logger.log(
            log_level,
            '%d de %d imagens sem arquivo encontrado (diretório de imagens: %r). '
            'Confira o diretório e os nomes dos arquivos.',
            missing_count,
            len(records),
            images_dir,
        )

    return records


# ===========================================================================
# Seção 2 — Agregações sobre os registros (sem tocar em disco)
# ===========================================================================

def _ids_by_status(records: Dict[Any, Dict[str, Any]], status: str) -> List[Any]:
    return sorted(image_id for image_id, record in records.items() if record['status'] == status)


def _readable_records(records: Dict[Any, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Registros das imagens que decodificaram."""
    return [record for record in records.values() if record['status'] == IMAGE_STATUS_OK]


def _mismatched_dimension_ids(
    normalized_data: Dict[str, Any],
    records: Dict[Any, Dict[str, Any]],
) -> List[Any]:
    """Imagens cujo tamanho real difere do declarado em 'images' (se o json não declara, não compara)."""
    mismatched_ids = []
    for image_id, record in records.items():
        if record['status'] != IMAGE_STATUS_OK:
            continue

        declared_info = normalized_data['images'].get(image_id) or {}
        declared_width, declared_height = declared_info.get('width'), declared_info.get('height')
        if declared_width is None or declared_height is None:
            continue
        if (record['largura'], record['altura']) != (declared_width, declared_height):
            mismatched_ids.append(image_id)

    return sorted(mismatched_ids)


def _distinct_values(records: Dict[Any, Dict[str, Any]], field_name: str) -> List[str]:
    return sorted({record[field_name] for record in _readable_records(records) if record[field_name] is not None})


def _found_dimensions(records: Dict[Any, Dict[str, Any]]) -> List[str]:
    """Dimensões distintas como 'LxA', em ordem crescente de largura e altura."""
    dimension_pairs = sorted({(record['largura'], record['altura']) for record in _readable_records(records)})
    return [f'{width}x{height}' for width, height in dimension_pairs]


def _dimension_range(records: Dict[Any, Dict[str, Any]]) -> Dict[str, Optional[int]]:
    """Menor e maior largura e altura entre as imagens legíveis (None se não houver nenhuma)."""
    readable = _readable_records(records)
    widths = [record['largura'] for record in readable]
    heights = [record['altura'] for record in readable]

    return {
        RANGE_MIN_WIDTH: min(widths) if widths else None,
        RANGE_MAX_WIDTH: max(widths) if widths else None,
        RANGE_MIN_HEIGHT: min(heights) if heights else None,
        RANGE_MAX_HEIGHT: max(heights) if heights else None,
    }


def _summarize_low_quality(
    records: Dict[Any, Dict[str, Any]],
    criteria: Tuple[Tuple[str, QualityCriterion], ...],
) -> Tuple[Union[int, str], Union[List[Any], str]]:
    """(número, lista) de baixa qualidade; 'a definir' nos dois enquanto não há critério."""
    if not criteria:
        return TO_BE_DEFINED, TO_BE_DEFINED

    low_quality_ids = sorted(image_id for image_id, record in records.items() if record['baixa_qualidade'])
    return len(low_quality_ids), low_quality_ids


# --- Critérios de exclusão de imagem ---------------------------------------------
# Cada critério recebe o registro da imagem e devolve True se ela deve ser excluída.

def _is_corrupted_image(record: Dict[str, Any]) -> bool:
    return record['status'] == IMAGE_STATUS_CORRUPTED


def _is_missing_image(record: Dict[str, Any]) -> bool:
    return record['status'] == IMAGE_STATUS_MISSING


def _is_low_quality_image(record: Dict[str, Any]) -> bool:
    return bool(record['baixa_qualidade'])


# Registro dos critérios: (motivo, função). Acrescentar ou retirar um critério (por
# exemplo, passar a excluir também dimensão divergente) é mexer só aqui.
IMAGE_EXCLUSION_CRITERIA: Tuple[Tuple[str, Callable[[Dict[str, Any]], bool]], ...] = (
    ('corrompida',      _is_corrupted_image),
    ('sem arquivo',     _is_missing_image),
    ('baixa qualidade', _is_low_quality_image),
)


def _excluded_images_with_reasons(records: Dict[Any, Dict[str, Any]]) -> Dict[Any, List[str]]:
    """{id: [motivos]} das imagens que atendem a algum critério de exclusão.

    Os motivos não saem na lista final (só os ids), mas ficam disponíveis para o
    registro das remoções em Dataset_avaliado (2.2).
    """
    excluded_map: Dict[Any, List[str]] = {}

    for image_id, record in records.items():
        reasons = [reason for reason, criterion_fn in IMAGE_EXCLUSION_CRITERIA if criterion_fn(record)]
        if reasons:
            excluded_map[image_id] = reasons

    return excluded_map


# ===========================================================================
# Seção 3 — Função mãe
# ===========================================================================

def _is_valid_input(normalized_data: Any, file_names_by_id: Any) -> bool:
    """Só 'images' (dict) é exigido de padrao: o módulo não depende de categories nem de annotations."""
    if not isinstance(normalized_data, dict) or not isinstance(normalized_data.get('images'), dict):
        logger.error("Estrutura padrão inválida: falta 'images' (dict).")
        return False
    if not isinstance(file_names_by_id, dict):
        logger.error('arquivos inválido: esperado dict {id: file_name}.')
        return False
    return True


def _build_images_summary(
    normalized_data: Dict[str, Any],
    records: Dict[Any, Dict[str, Any]],
    criteria: Tuple[Tuple[str, QualityCriterion], ...],
    excluded_ids: List[Any],
) -> Dict[str, Any]:
    """Monta o json de imagens a partir dos registros."""
    low_quality_count, low_quality_ids = _summarize_low_quality(records, criteria)
    corrupted_ids = _ids_by_status(records, IMAGE_STATUS_CORRUPTED)
    missing_ids = _ids_by_status(records, IMAGE_STATUS_MISSING)
    mismatched_ids = _mismatched_dimension_ids(normalized_data, records)

    return {
        KEY_NUM_LOW_QUALITY: low_quality_count,
        KEY_LIST_LOW_QUALITY: low_quality_ids,
        KEY_NUM_CORRUPTED: len(corrupted_ids),
        KEY_LIST_CORRUPTED: corrupted_ids,
        KEY_NUM_MISSING: len(missing_ids),
        KEY_LIST_MISSING: missing_ids,
        KEY_NUM_MISMATCHED: len(mismatched_ids),
        KEY_LIST_MISMATCHED: mismatched_ids,
        KEY_POST_CLEANUP_COUNT: len(normalized_data['images']) - len(excluded_ids),
        KEY_FORMATS_FOUND: _distinct_values(records, 'formato'),
        KEY_COLOR_MODES_FOUND: _distinct_values(records, 'modo'),
        KEY_DIMENSIONS_FOUND: _found_dimensions(records),
        KEY_DIMENSION_RANGE: _dimension_range(records),
    }


def diagnose_images(
    normalized_data: Dict[str, Any],
    file_names_by_id: Dict[Any, Any],
    images_dir: Any = None,
    low_quality_criteria: Optional[Iterable[Tuple[str, QualityCriterion]]] = None,
) -> Dict[str, Dict[str, Any]]:
    """Inspeciona os arquivos de imagem e devolve os dois fragmentos do diagnóstico.

    padrao                    : saída de normalize_coco.normalize_coco.
    arquivos                  : saída de normalize_coco.extract_file_names.
    diretorio                 : pasta das imagens (opcional).
    criterios_baixa_qualidade : critérios (nome, função) que substituem
                                LOW_QUALITY_CRITERIA nesta chamada (opcional).
                                Prioridade: parâmetro > LOW_QUALITY_CRITERIA global.

    Retorna {'imagens': {...}, 'exclusoes': {'imagens': {'imagens excluidas': [...]}}}
    ou {} se a entrada for inválida (com erro no log).
    """
    if not _is_valid_input(normalized_data, file_names_by_id):
        return {}

    criteria = (
        LOW_QUALITY_CRITERIA
        if low_quality_criteria is None
        else tuple(low_quality_criteria)
    )

    records = _inspect_all_images(normalized_data, file_names_by_id, images_dir, criteria)
    excluded_ids = sorted(_excluded_images_with_reasons(records))

    return {
        SECTION_IMAGES: _build_images_summary(normalized_data, records, criteria, excluded_ids),
        SECTION_EXCLUSIONS: {EXCLUSION_KEY_IMAGES: {EXCLUSION_KEY_EXCLUDED_IMAGES: excluded_ids}},
    }


def get_excluded_image_ids(diagnosis_result: Any) -> List[Any]:
    """Ids das imagens excluídas, lidos do retorno de diagnostico_imagens.

    Quem consome a exclusão (por exemplo, diagnostico.diagnostico) usa esta função em
    vez de conhecer o aninhamento do fragmento: se a estrutura mudar, muda só aqui.
    Devolve [] se o retorno for vazio ou inválido.
    """
    if not isinstance(diagnosis_result, dict):
        return []
    exclusions_section = diagnosis_result.get(SECTION_EXCLUSIONS) or {}
    return list((exclusions_section.get(EXCLUSION_KEY_IMAGES) or {}).get(EXCLUSION_KEY_EXCLUDED_IMAGES) or [])


# ===========================================================================
# Seção 4 — Utilitários para Plugins Externos (não quebram fluxo atual)
# ===========================================================================

def build_criteria_from_config(config: Dict[str, Any]) -> List[Tuple[str, QualityCriterion]]:
    """
    Constrói lista de critérios a partir de um dict de configuração (ex: YAML/JSON).

    Exemplo de config:
        {
            "metadados": {
                "min_largura": 640,
                "min_altura": 480,
                "formatos_permitidos": ["JPEG", "PNG", "TIFF"],
                "modos_cor_permitidos": ["RGB", "L"],
                "tamanho_min_bytes": 5000,
                "tamanho_max_bytes": 50000000
            },
            "pixel": {
                "nitidez_min_laplaciano": 100.0,
                "brilho_min": 30,
                "brilho_max": 220,
                "contraste_min": 15.0
            }
        }

    Retorna lista de tuplas (nome, funcao) pronta para passar a diagnose_images().
    Requer: opencv-python-headless, numpy, scikit-image (para critérios de pixel).
    """
    criteria: List[Tuple[str, QualityCriterion]] = []

    # Critérios de metadados (zero deps extras)
    meta = config.get('metadados', {})
    if meta.get('min_largura') is not None:
        criteria.append((
            'resolução mínima largura',
            lambda m, img, v=meta['min_largura']: m['largura'] >= v
        ))
    if meta.get('min_altura') is not None:
        criteria.append((
            'resolução mínima altura',
            lambda m, img, v=meta['min_altura']: m['altura'] >= v
        ))
    if meta.get('formatos_permitidos'):
        allowed = set(meta['formatos_permitidos'])
        criteria.append((
            'formato permitido',
            lambda m, img, a=allowed: m['formato'] in a
        ))
    if meta.get('modos_cor_permitidos'):
        allowed = set(meta['modos_cor_permitidos'])
        criteria.append((
            'modo de cor válido',
            lambda m, img, a=allowed: m['modo'] in a
        ))
    if meta.get('tamanho_min_bytes') is not None:
        criteria.append((
            'tamanho mínimo arquivo',
            lambda m, img, v=meta['tamanho_min_bytes']: m['tamanho_bytes'] >= v
        ))
    if meta.get('tamanho_max_bytes') is not None:
        criteria.append((
            'tamanho máximo arquivo',
            lambda m, img, v=meta['tamanho_max_bytes']: m['tamanho_bytes'] <= v
        ))

    # Critérios de pixel (requerem OpenCV + NumPy + PIL.ImageStat)
    pixel = config.get('pixel', {})
    if pixel:
        try:
            import cv2
            import numpy as np
            from PIL import ImageStat
        except ImportError:
            logger.warning('Critérios de pixel ignorados: instale opencv-python-headless, numpy, scikit-image')
        else:
            def _pil_to_cv2(pil_img: PILImage) -> np.ndarray:
                rgb = np.array(pil_img.convert('RGB'))
                return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

            if pixel.get('nitidez_min_laplaciano') is not None:
                thresh = pixel['nitidez_min_laplaciano']
                criteria.append((
                    'nitidez (Laplaciano)',
                    lambda m, img, t=thresh: cv2.Laplacian(
                        cv2.cvtColor(_pil_to_cv2(img), cv2.COLOR_BGR2GRAY), cv2.CV_64F
                    ).var() > t
                ))
            if pixel.get('brilho_min') is not None or pixel.get('brilho_max') is not None:
                bmin = pixel.get('brilho_min', 0)
                bmax = pixel.get('brilho_max', 255)
                criteria.append((
                    'brilho adequado',
                    lambda m, img, lo=bmin, hi=bmax: lo <= ImageStat.Stat(img.convert('L')).mean[0] <= hi
                ))
            if pixel.get('contraste_min') is not None:
                thresh = pixel['contraste_min']
                criteria.append((
                    'contraste suficiente',
                    lambda m, img, t=thresh: ImageStat.Stat(img.convert('L')).stddev[0] > t
                ))

    return criteria


# ===========================================================================
# Execução de teste / visualização (a abertura do json é só da demonstração)
# ===========================================================================

if __name__ == '__main__':
    import json
    import sys

    from normalize_coco import normalize_coco, extract_file_names

    json_path = sys.argv[1] if len(sys.argv) > 1 else 'ParasitoBank.json'
    images_folder = sys.argv[2] if len(sys.argv) > 2 else None
    with open(json_path, encoding='utf-8') as file:
        coco_data = json.load(file)

    diagnosis_result = diagnose_images(
        normalize_coco(coco_data),
        extract_file_names(coco_data),
        images_folder,
    )
    print(json.dumps(diagnosis_result, ensure_ascii=False, indent=2))