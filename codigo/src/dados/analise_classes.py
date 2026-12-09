"""Diagnóstico do dataset sobre a estrutura padrão do projeto Parasito Bank
(pontos 2.1 e 2.2 do plano; bloco "análise por classe" da ficha de campos).

Este arquivo vai CRESCER: cada extração do diagnóstico entra aqui como uma
seção própria, com uma função pública própria. Hoje existem duas, reunidas
pela função mãe da seção 4:

    analyze_by_class(normalized_data, excluded_image_ids=None)   # seção 2
    analyze_general(normalized_data, excluded_image_ids=None)    # seção 3
    diagnose_dataset(normalized_data, excluded_image_ids=None) # seção 4 (função mãe)

Entrada : dict gerado por normalize_coco.normalize_coco:
          {'categories': {id: nome}, 'images': {id: {...}}, 'annotations': {id: {...}}}
Saída   : diagnose_dataset() devolve os dois dicts NO MESMO NÍVEL, prontos para o
          orquestrador de camada superior juntá-los ao dict de count_basic_info:

              {'analise_por_classe': {...}, 'analise_geral': {...}}

          O módulo não conhece o dict geral nem a chave de count_basic_info.
"""

import logging
import math
from collections import Counter
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Optional, Tuple

logger = logging.getLogger(__name__)

REQUIRED_KEYS = ('categories', 'images', 'annotations')
DECIMAL_PLACES = 2
INCLUDE_TO_BE_DEFINED = 'a definir'

# Nomes das chaves da saída de analyze_by_class --------------------------------
KEY_INCLUDE = 'incluir'
KEY_IMAGES_INFO = 'info_Imgs'
KEY_INITIAL = 'inicio'
KEY_POST_CLEANUP = 'Após Limpeza'

KEY_CLASS_IMAGES = 'total de imagens da classe'
KEY_CLASS_INSTANCES = 'total de instancias'
KEY_DATASET_IMAGE_SHARE = 'porcentagem de participação no dataset'
KEY_DATASET_INSTANCE_SHARE = 'porcentagem de participação das instancias em dataset'
KEY_AVG_INSTANCES_PER_IMAGE = 'média de instancia por imagem'

KEY_POST_CLASS_IMAGES = 'total de imagens da classe após limpeza'
KEY_POST_CLASS_INSTANCES = 'total de instancias após limpeza'
KEY_POST_DATASET_IMAGE_SHARE = 'porcentagem de participação no dataset pós limpeza'
KEY_POST_DATASET_INSTANCE_SHARE = 'porcentagem de participação das instancias em dataset após limpeza'
KEY_POST_AVG_INSTANCES_PER_IMAGE = 'média de instancias por imagem pós limpeza'

KEY_EXCLUDED_IMAGE_LIST = 'lista_imagens_excluidas'
KEY_EXCLUDED_IMAGE_COUNT = 'número de imagens excluídas'
KEY_EXCLUDED_INSTANCE_COUNT = 'número de instancias excluidas'
KEY_AVG_INSTANCE_SIZE = 'tamanho médio das instancias da classe'

NO_EXCLUSIONS: FrozenSet[int] = frozenset()

# Parâmetros da análise geral (a mover para configs/dados.yaml quando existir) ----
BOUND_TOLERANCE_PX = 1.0     # folga, em pixels, para uma caixa "fora dos limites" (ruído de arredondamento)
FRACTION_DECIMAL_PLACES = 4  # casas decimais da escala em fração da imagem

# Nomes das seções devolvidas por diagnose_dataset() ------------------------------
KEY_SECTION_BY_CLASS = 'analise_por_classe'
KEY_SECTION_GENERAL = 'analise_geral'

# Nomes das chaves da saída de analyze_general ----------------------------------
KEY_GEN_IMGS_WITHOUT_ANN_COUNT = 'número de imagens sem anotação'
KEY_GEN_IMGS_WITHOUT_ANN_LIST = 'lista_imagens_sem_anotação'
KEY_GEN_INVALID_ANNS_COUNT = 'número de anotações inválidas'
KEY_GEN_INVALID_ANNS_LIST = 'lista_anotações_inválidas'
# As chaves abaixo agora representam anotações em imagens EXCLUÍDAS (não "sem imagem")
KEY_GEN_ANNS_WITHOUT_IMG_COUNT = 'número de anotações sem imagens'
KEY_GEN_ANNS_WITHOUT_IMG_LIST = 'lista_anotações_sem_imagens'

KEY_GEN_ANN_ANALYSIS_RESULT = 'resultado da análise de anotações'
KEY_GEN_POST_CLASSES_COUNT = 'número de classes pós limpeza'
KEY_GEN_POST_INSTANCES_COUNT = 'número de instancias pós limpeza'
KEY_GEN_POST_CLASSES = 'classes pós limpeza'

KEY_GEN_SCALE = 'escala mínima, média e máxima de instância'
KEY_GEN_SCALE_FRACTION = 'escala mínima, média e máxima de instância (fração da imagem)'
KEY_SCALE_MIN = 'escala mínima'
KEY_SCALE_MEAN = 'escala média'
KEY_SCALE_MAX = 'escala máxima'

KEY_GEN_FREQ_RATIO = 'razão entre classe mais e menos frequente'


# ===========================================================================
# Seção 1 — Utilitários compartilhados (usados por todas as extrações)
# ===========================================================================

def _is_valid_structure(normalized_data: Any) -> bool:
    """A estrutura padrão precisa ser um dict com as três chaves, cada uma um dict."""
    if not isinstance(normalized_data, dict):
        return False

    invalid_keys = [
        required_key
        for required_key in REQUIRED_KEYS
        if not isinstance(normalized_data.get(required_key), dict)
    ]
    if invalid_keys:
        logger.error('Estrutura padrão inválida: chaves ausentes ou que não são dict: %s', invalid_keys)
        return False
    return True


def _safe_ratio(numerator: float, denominator: float) -> Optional[float]:
    """numerator / denominator arredondado; None se o denominador for zero."""
    if not denominator:
        return None
    return round(numerator / denominator, DECIMAL_PLACES)


def _safe_percentage(part: float, total: float) -> Optional[float]:
    """part / total em porcentagem (0-100); None se o total for zero."""
    if not total:
        return None
    return round(100 * part / total, DECIMAL_PLACES)


def _bbox_area(bbox: Any) -> Optional[float]:
    """Área da caixa (largura x altura, em pixels²); None se o bbox for inutilizável."""
    try:
        _, _, width, height = bbox
        return float(width) * float(height)
    except (TypeError, ValueError):
        return None


# ===========================================================================
# Seção 2 — Análise por classe
# ===========================================================================

def _normalize_exclusions(
    normalized_data: Dict[str, Any],
    excluded_image_ids: Optional[Iterable[int]],
) -> FrozenSet[int]:
    """Ids de imagens excluídas -> conjunto. Ids que não existem em 'images' são ignorados com aviso."""
    if not excluded_image_ids:
        return NO_EXCLUSIONS

    requested_ids = set(excluded_image_ids)
    valid_ids = {image_id for image_id in requested_ids if image_id in normalized_data['images']}

    if requested_ids - valid_ids:
        logger.warning(
            'imagens_excluidas: ids inexistentes em images (ignorados): %s',
            sorted(requested_ids - valid_ids, key=str),
        )
    return frozenset(valid_ids)


def _dataset_totals(normalized_data: Dict[str, Any], excluded_ids: FrozenSet[int]) -> Dict[str, int]:
    """Totais do dataset, antes e depois da exclusão (denominadores das porcentagens)."""
    total_images = len(normalized_data['images'])
    total_instances = len(normalized_data['annotations'])
    excluded_instances = sum(
        1
        for annotation in normalized_data['annotations'].values()
        if annotation.get('image_id') in excluded_ids
    )

    return {
        'imagens': total_images,
        'instancias': total_instances,
        'imagens_pos': total_images - len(excluded_ids),
        'instancias_pos': total_instances - excluded_instances,
    }


def _group_annotations_by_class(normalized_data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """Uma passada pelas anotações, agrupando por classe."""
    class_names = list(normalized_data['categories'].values())
    if len(set(class_names)) != len(class_names):
        logger.warning('Há nomes de classe repetidos em categories; as contagens serão mescladas.')

    class_groups: Dict[str, Dict[str, Any]] = {
        class_name: {
            'por_imagem': Counter(),
            'sem_imagem': 0,
            'soma_tamanho': 0.0,
            'n_tamanho': 0,
        }
        for class_name in class_names
    }

    unknown_class_count = 0
    for annotation in normalized_data['annotations'].values():
        class_group = class_groups.get(annotation.get('classe'))
        if class_group is None:
            unknown_class_count += 1
            continue

        image_id = annotation.get('image_id')
        if image_id is None:
            class_group['sem_imagem'] += 1
        else:
            class_group['por_imagem'][image_id] += 1

        bbox_area = _bbox_area(annotation.get('bbox'))
        if bbox_area is not None:
            class_group['soma_tamanho'] += bbox_area
            class_group['n_tamanho'] += 1

    if unknown_class_count:
        logger.warning(
            '%d anotação(ões) sem classe válida ficaram fora da análise por classe.',
            unknown_class_count,
        )

    return class_groups


def _count_class_images(class_group: Dict[str, Any], excluded_ids: FrozenSet[int]) -> int:
    """Imagens distintas da classe, sem as excluídas."""
    return sum(1 for image_id in class_group['por_imagem'] if image_id not in excluded_ids)


def _count_class_instances(class_group: Dict[str, Any], excluded_ids: FrozenSet[int]) -> int:
    """Instâncias da classe, sem as que estão em imagens excluídas."""
    in_images_count = sum(
        count
        for image_id, count in class_group['por_imagem'].items()
        if image_id not in excluded_ids
    )
    return in_images_count + class_group['sem_imagem']


def _build_initial_block(class_group: Dict[str, Any], totals: Dict[str, int]) -> Dict[str, Any]:
    """Números da classe nos dados brutos."""
    image_count = _count_class_images(class_group, NO_EXCLUSIONS)
    instance_count = _count_class_instances(class_group, NO_EXCLUSIONS)

    return {
        KEY_CLASS_IMAGES: image_count,
        KEY_CLASS_INSTANCES: instance_count,
        KEY_DATASET_IMAGE_SHARE: _safe_percentage(image_count, totals['imagens']),
        KEY_DATASET_INSTANCE_SHARE: _safe_percentage(instance_count, totals['instancias']),
        KEY_AVG_INSTANCES_PER_IMAGE: _safe_ratio(instance_count, image_count),
    }


def _build_post_cleanup_block(
    class_group: Dict[str, Any],
    totals: Dict[str, int],
    excluded_ids: FrozenSet[int],
) -> Dict[str, Any]:
    """Números da classe depois de descontar as imagens excluídas."""
    image_count = _count_class_images(class_group, excluded_ids)
    instance_count = _count_class_instances(class_group, excluded_ids)

    return {
        KEY_POST_CLASS_IMAGES: image_count,
        KEY_POST_CLASS_INSTANCES: instance_count,
        KEY_POST_DATASET_IMAGE_SHARE: _safe_percentage(image_count, totals['imagens_pos']),
        KEY_POST_DATASET_INSTANCE_SHARE: _safe_percentage(instance_count, totals['instancias_pos']),
        KEY_POST_AVG_INSTANCES_PER_IMAGE: _safe_ratio(instance_count, image_count),
    }


def _decide_inclusion(initial_block: Dict[str, Any], post_cleanup_block: Dict[str, Any]) -> str:
    """Define o campo 'incluir'. PONTO ÚNICO a alterar quando os critérios forem decididos."""
    return INCLUDE_TO_BE_DEFINED


def _build_class_summary(
    class_group: Dict[str, Any],
    totals: Dict[str, int],
    excluded_ids: FrozenSet[int],
) -> Dict[str, Any]:
    """Monta o bloco completo de uma classe."""
    initial_block = _build_initial_block(class_group, totals)
    post_cleanup_block = _build_post_cleanup_block(class_group, totals, excluded_ids)

    excluded_images: List[Any] = sorted(
        image_id for image_id in class_group['por_imagem'] if image_id in excluded_ids
    )

    return {
        KEY_INCLUDE: _decide_inclusion(initial_block, post_cleanup_block),
        KEY_IMAGES_INFO: {
            KEY_INITIAL: initial_block,
            KEY_POST_CLEANUP: post_cleanup_block,
            KEY_EXCLUDED_IMAGE_LIST: excluded_images,
            KEY_EXCLUDED_IMAGE_COUNT: len(excluded_images),
            KEY_EXCLUDED_INSTANCE_COUNT: initial_block[KEY_CLASS_INSTANCES] - post_cleanup_block[KEY_POST_CLASS_INSTANCES],
            KEY_AVG_INSTANCE_SIZE: _safe_ratio(class_group['soma_tamanho'], class_group['n_tamanho']),
        },
    }


def analyze_by_class(
    normalized_data: Dict[str, Any],
    excluded_image_ids: Optional[Iterable[int]] = None,
) -> Dict[str, Dict[str, Any]]:
    """Análise por classe da estrutura padrão (função pública desta seção)."""
    if not _is_valid_structure(normalized_data):
        return {}

    excluded_ids = _normalize_exclusions(normalized_data, excluded_image_ids)
    totals = _dataset_totals(normalized_data, excluded_ids)
    class_groups = _group_annotations_by_class(normalized_data)

    return {
        class_name: _build_class_summary(class_group, totals, excluded_ids)
        for class_name, class_group in class_groups.items()
    }


# ===========================================================================
# Seção 3 — Análise geral
# ===========================================================================

def _to_finite_float(value: Any) -> Optional[float]:
    """float finito, ou None (booleanos e não numéricos não contam)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value) if math.isfinite(value) else None


def _parse_bbox(bbox: Any) -> Optional[Tuple[float, float, float, float]]:
    """(x, y, largura, altura) como floats, ou None se não for lista/tupla de 4 números finitos."""
    if not isinstance(bbox, (list, tuple)) or len(bbox) != 4:
        return None

    parsed_values = [_to_finite_float(coord) for coord in bbox]
    if any(coord is None for coord in parsed_values):
        return None
    return tuple(parsed_values)  # type: ignore[return-value]


def _parse_image_dimensions(image_info: Any) -> Optional[Tuple[float, float]]:
    """(largura, altura) da imagem, ou None se faltarem ou forem inválidas."""
    if not isinstance(image_info, dict):
        return None

    width = _to_finite_float(image_info.get('width'))
    height = _to_finite_float(image_info.get('height'))
    if not width or not height or width <= 0 or height <= 0:
        return None
    return width, height


# --- Regras de anotação inválida (A CONFIRMAR; ver decisões no topo) -------------

def _rule_malformed_bbox(annotation, bbox_tuple, image_info, valid_classes) -> bool:
    return bbox_tuple is None


def _rule_non_positive_dimensions(annotation, bbox_tuple, image_info, valid_classes) -> bool:
    return bbox_tuple is not None and (bbox_tuple[2] <= 0 or bbox_tuple[3] <= 0)


def _rule_out_of_bounds(annotation, bbox_tuple, image_info, valid_classes) -> bool:
    image_dims = _parse_image_dimensions(image_info)
    if bbox_tuple is None or image_dims is None:
        return False

    x_pos, y_pos, width, height = bbox_tuple
    image_width, image_height = image_dims
    return (
        x_pos < -BOUND_TOLERANCE_PX
        or y_pos < -BOUND_TOLERANCE_PX
        or x_pos + width > image_width + BOUND_TOLERANCE_PX
        or y_pos + height > image_height + BOUND_TOLERANCE_PX
    )


def _rule_unknown_class(annotation, bbox_tuple, image_info, valid_classes) -> bool:
    return annotation.get('classe') not in valid_classes


INVALID_ANNOTATION_RULES: Tuple[Tuple[str, Callable[..., bool]], ...] = (
    ('bbox malformado',                  _rule_malformed_bbox),
    ('largura ou altura não positiva',   _rule_non_positive_dimensions),
    ('caixa fora dos limites da imagem', _rule_out_of_bounds),
    ('classe inexistente',               _rule_unknown_class),
)


def _find_invalid_annotations(normalized_data: Dict[str, Any]) -> Dict[Any, List[str]]:
    """{id_da_anotação: [motivos]} das anotações que violam alguma regra."""
    valid_classes = set(normalized_data['categories'].values())
    invalid_map: Dict[Any, List[str]] = {}

    for annotation_id, annotation in normalized_data['annotations'].items():
        bbox_tuple = _parse_bbox(annotation.get('bbox'))
        image_info = normalized_data['images'].get(annotation.get('image_id'))

        reasons = [
            reason
            for reason, rule_fn in INVALID_ANNOTATION_RULES
            if rule_fn(annotation, bbox_tuple, image_info, valid_classes)
        ]
        if reasons:
            invalid_map[annotation_id] = reasons

    return invalid_map


def _find_images_without_annotation(normalized_data: Dict[str, Any]) -> List[Any]:
    """Ids das imagens que nenhuma anotação referencia."""
    used_image_ids = {annotation.get('image_id') for annotation in normalized_data['annotations'].values()}
    return sorted(image_id for image_id in normalized_data['images'] if image_id not in used_image_ids)


def _find_annotations_on_excluded_images(
    normalized_data: Dict[str, Any],
    excluded_image_ids: FrozenSet[int],
) -> List[Any]:
    """Ids das anotações que estão em imagens marcadas como excluidas."""
    if not excluded_image_ids:
        return []
    return sorted(
        annotation_id
        for annotation_id, annotation in normalized_data['annotations'].items()
        if annotation.get('image_id') in excluded_image_ids
    )


def _build_post_cleanup_annotations(
    normalized_data: Dict[str, Any],
    invalid_annotation_ids: Iterable[Any],
    excluded_ids: FrozenSet[int],
) -> Dict[str, Any]:
    """Classes e instâncias que sobram depois de remover inválidas e as de imagens excluídas."""
    removed_ids = set(invalid_annotation_ids)
    removed_ids |= {
        annotation_id
        for annotation_id, annotation in normalized_data['annotations'].items()
        if annotation.get('image_id') in excluded_ids
    }

    remaining_anns = [
        annotation
        for annotation_id, annotation in normalized_data['annotations'].items()
        if annotation_id not in removed_ids
    ]
    present_classes = {annotation.get('classe') for annotation in remaining_anns}
    post_cleanup_classes = list(
        dict.fromkeys(
            class_name
            for class_name in normalized_data['categories'].values()
            if class_name in present_classes
        )
    )

    return {
        KEY_GEN_POST_CLASSES_COUNT: len(post_cleanup_classes),
        KEY_GEN_POST_INSTANCES_COUNT: len(remaining_anns),
        KEY_GEN_POST_CLASSES: post_cleanup_classes,
    }


def _summarize_stats(values: List[float], decimals: int) -> Dict[str, Optional[float]]:
    """Mínimo, média e máximo (None nos três se não houver valores)."""
    if not values:
        return {KEY_SCALE_MIN: None, KEY_SCALE_MEAN: None, KEY_SCALE_MAX: None}

    return {
        KEY_SCALE_MIN: round(min(values), decimals),
        KEY_SCALE_MEAN: round(sum(values) / len(values), decimals),
        KEY_SCALE_MAX: round(max(values), decimals),
    }


def _compute_instance_scales(normalized_data: Dict[str, Any]) -> Dict[str, Dict[str, Optional[float]]]:
    """Escala (lado equivalente) das instâncias, em pixels e em fração da imagem."""
    in_pixels: List[float] = []
    in_fraction: List[float] = []

    for annotation in normalized_data['annotations'].values():
        bbox_tuple = _parse_bbox(annotation.get('bbox'))
        if bbox_tuple is None or bbox_tuple[2] <= 0 or bbox_tuple[3] <= 0:
            continue

        equivalent_side = math.sqrt(bbox_tuple[2] * bbox_tuple[3])
        in_pixels.append(equivalent_side)

        image_dims = _parse_image_dimensions(normalized_data['images'].get(annotation.get('image_id')))
        if image_dims is not None:
            in_fraction.append(equivalent_side / math.sqrt(image_dims[0] * image_dims[1]))

    return {
        KEY_GEN_SCALE: _summarize_stats(in_pixels, DECIMAL_PLACES),
        KEY_GEN_SCALE_FRACTION: _summarize_stats(in_fraction, FRACTION_DECIMAL_PLACES),
    }


def _most_to_least_frequent_ratio(normalized_data: Dict[str, Any]) -> Optional[float]:
    """Instâncias da classe mais frequente / da menos frequente (só classes com >= 1 instância)."""
    valid_classes = set(normalized_data['categories'].values())
    class_counts = Counter(
        annotation.get('classe')
        for annotation in normalized_data['annotations'].values()
        if annotation.get('classe') in valid_classes
    )

    if not class_counts:
        return None
    return _safe_ratio(max(class_counts.values()), min(class_counts.values()))


def analyze_general(
    normalized_data: Dict[str, Any],
    excluded_image_ids: Optional[Iterable[int]] = None,
) -> Dict[str, Any]:
    """Análise geral da estrutura padrão (função pública desta seção)."""
    if not _is_valid_structure(normalized_data):
        return {}

    excluded_ids = _normalize_exclusions(normalized_data, excluded_image_ids)

    unannotated_img_ids = _find_images_without_annotation(normalized_data)
    invalid_annotation_ids = sorted(_find_invalid_annotations(normalized_data))
    anns_on_excluded_ids = _find_annotations_on_excluded_images(normalized_data, excluded_ids)

    post_cleanup = _build_post_cleanup_annotations(
        normalized_data,
        invalid_annotation_ids,
        excluded_ids,
    )

    analysis_result: Dict[str, Any] = {
        KEY_GEN_IMGS_WITHOUT_ANN_COUNT: len(unannotated_img_ids),
        KEY_GEN_IMGS_WITHOUT_ANN_LIST: unannotated_img_ids,
        KEY_GEN_INVALID_ANNS_COUNT: len(invalid_annotation_ids),
        KEY_GEN_INVALID_ANNS_LIST: invalid_annotation_ids,
        # Estas chaves agora representam anotações em imagens EXCLUÍDAS
        KEY_GEN_ANNS_WITHOUT_IMG_COUNT: len(anns_on_excluded_ids),
        KEY_GEN_ANNS_WITHOUT_IMG_LIST: anns_on_excluded_ids,
        KEY_GEN_ANN_ANALYSIS_RESULT: post_cleanup,
    }
    analysis_result.update(_compute_instance_scales(normalized_data))
    analysis_result[KEY_GEN_FREQ_RATIO] = _most_to_least_frequent_ratio(normalized_data)

    return analysis_result


# ===========================================================================
# Seção 4 — Função mãe do diagnóstico
# ===========================================================================

def diagnose_dataset(
    normalized_data: Dict[str, Any],
    excluded_image_ids: Optional[Iterable[int]] = None,
) -> Dict[str, Dict[str, Any]]:
    """Executa as extrações do diagnóstico e devolve os dicts no MESMO nível."""
    if not _is_valid_structure(normalized_data):
        return {}

    excluded_ids = _normalize_exclusions(normalized_data, excluded_image_ids)

    return {
        KEY_SECTION_BY_CLASS: analyze_by_class(normalized_data, excluded_ids),
        KEY_SECTION_GENERAL: analyze_general(normalized_data, excluded_ids),
    }


# ===========================================================================
# Execução de teste / visualização (a abertura do arquivo é só da demonstração)
# ===========================================================================

if __name__ == '__main__':
    import json
    import sys

    from contador_info_base import count_basic_info
    from normalize_coco import normalize_coco

    dataset_path = sys.argv[1] if len(sys.argv) > 1 else 'ParasitoBank.json'
    with open(dataset_path, encoding='utf-8') as file:
        coco_data = json.load(file)

    normalized_data = normalize_coco(coco_data)

    # Simula o orquestrador de camada superior: os três dicts no mesmo nível.
    dataset: Dict[str, Any] = {'contagem_basica': count_basic_info(normalized_data)}
    dataset.update(diagnose_dataset(normalized_data))

    # A análise por classe é longa: na demonstração mostra só os nomes das classes.
    summary = dict(dataset)
    summary[KEY_SECTION_BY_CLASS] = list(dataset.get(KEY_SECTION_BY_CLASS, {}))
    print(json.dumps(summary, ensure_ascii=False, indent=2))