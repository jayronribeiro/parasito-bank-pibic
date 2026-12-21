"""Conversão de um dict no formato COCO para a estrutura padrão do projeto
Parasito Bank (pontos 1.3 e 4.1 do plano de trabalho).

Entrada : dict já aberto (chaves 'categories', 'images', 'annotations').
Saída   : dict padronizado, base para a extração posterior dos campos da
          ficha de diagnóstico e limpeza (2.1 / 2.2):

    {
      'categories':  {1: 'chillomastix', 2: 'giardia', ...},
      'images':      {1: {'width': 2168, 'height': 2035}, ...},
      'annotations': {1: {'image_id': 1, 'bbox': [x, y, w, h],
                          'area': 17160.08, 'classe': 'entamoebaColi'}, ...}
    }

Decisões de projeto
- Todas as chaves de saída são sequenciais e começam em 1, independentemente
  de o COCO de origem ser 0-based, 1-based ou ter ids com "buracos".
- Os ids originais NÃO são somados/subtraídos: cada função devolve um mapa
  {id_original: id_novo} e a etapa seguinte usa esse mapa. Assim
  'image_id' e 'classe' sempre apontam para o item correto.
- Este módulo só reestrutura. Não remove nem corrige dados (isso é 2.2):
  referências quebradas viram None e são avisadas via logging, para que o
  diagnóstico posterior as conte como "anotações sem imagem" / inválidas.
- A caixa (bbox) é mantida como está no COCO: [x, y, largura, altura] em pixels.
- O 'file_name' NÃO entra na estrutura padrão. Quem precisa abrir as imagens usa
  extract_file_names(coco), que devolve {novo_id: file_name} com EXATAMENTE os
  mesmos ids de normalize_coco (as duas funções usam _sorted_images).
- Exportação YOLO: usa IDs globais de classes (canônicos) e formato 'class_id x y w h'.
"""

import logging
import os
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple, Optional, Iterable

logger = logging.getLogger(__name__)

# Chaves obrigatórias do COCO (usadas para validar a entrada).
# A ordem de processamento está em normalize_coco: 'annotations' depende dos
# mapas de id de 'categories' e 'images'.
REQUIRED_COCO_KEYS = ('categories', 'images', 'annotations')

# Tipos de retorno das funções de etapa
IdMap = Dict[int, int]

# Caminho padrão do mapeamento de classes
CLASS_MAPPING_PATH = Path(__file__).resolve().parents[2] / 'config' / 'class_mapping.json'

# Tolerância para considerar bbox fora dos limites (em pixels)
BOUND_TOLERANCE_PX = 1.0

# Categorias de porcentagem fora da imagem para visualização
VIZ_OUTSIDE_CATEGORIES = [
    (0, 50, '0_50_fora'),
    (51, 75, '51_75_fora'),
    (76, 95, '76_95_fora'),
    (96, 100, '96_100_fora'),
]


def normalize_filename(base_name: str, dataset_prefix: str, dominant_class: Optional[str] = None) -> str:
    """
    Normaliza nome de arquivo para formato YOLO compatível.

    Formato: {dataset_prefix}_{classe_normalizada}_{numero}
    - Tudo em minúsculas
    - Espaços substituídos por underscore
    - Caracteres especiais removidos

    Args:
        base_name: Nome base original (ex: 'Ascaris lumbricoides_0001' ou 'parasiteField100')
        dataset_prefix: Prefixo do dataset (ex: 'parasitobank', 'chulaparasiteegg11')
        dominant_class: Classe dominante opcional (ex: 'Ascaris lumbricoides')

    Returns:
        Nome normalizado sem extensão
    """
    import re

    # Se temos a classe dominante, usar ela + extrair número do base_name
    if dominant_class:
        # Normaliza nome da classe: minúsculas, espaços -> underscore, remove chars especiais
        class_norm = re.sub(r'[^a-z0-9_]', '', dominant_class.lower().replace(' ', '_').replace('-', '_'))
        # Tenta extrair número do final do base_name
        num_match = re.search(r'(\d+)$', base_name)
        number = num_match.group(1) if num_match else '0000'
        return f'{dataset_prefix}_{class_norm}_{number}'

    # Fallback: normaliza o base_name original
    normalized = re.sub(r'[^a-z0-9_]', '', base_name.lower().replace(' ', '_').replace('-', '_'))
    # Remove prefixo duplicado se já estiver presente
    if normalized.startswith(f'{dataset_prefix}_'):
        return normalized
    return f'{dataset_prefix}_{normalized}'


def _calculate_bbox_outside_percentage(bbox: Tuple[float, float, float, float], img_w: float, img_h: float) -> float:
    """
    Calcula a porcentagem da bbox que está FORA da imagem.

    Args:
        bbox: (x, y, w, h) em pixels
        img_w, img_h: dimensões da imagem

    Returns:
        Porcentagem (0-100) da área da bbox fora da imagem
    """
    x, y, w, h = bbox
    if w <= 0 or h <= 0:
        return 100.0

    # Área total da bbox
    total_area = w * h

    # Intersecção com a imagem
    x_in = max(0, x)
    y_in = max(0, y)
    x_out = min(img_w, x + w)
    y_out = min(img_h, y + h)

    inter_w = max(0, x_out - x_in)
    inter_h = max(0, y_out - y_in)
    inside_area = inter_w * inter_h

    outside_area = total_area - inside_area
    return (outside_area / total_area) * 100.0


def _get_viz_category_folder(outside_pct: float) -> str:
    """Retorna o nome da pasta baseada na porcentagem fora da imagem."""
    for min_pct, max_pct, folder in VIZ_OUTSIDE_CATEGORIES:
        if min_pct <= outside_pct <= max_pct:
            return folder
    return '96_100_fora'  # fallback


# ---------------------------------------------------------------------------
# Etapas: uma função por chave do COCO
# ---------------------------------------------------------------------------

def _extract_categories(categories: List[Dict[str, Any]]) -> Tuple[Dict[int, str], IdMap]:
    """categories -> {novo_id: nome} e mapa {id_original: novo_id}.

    O nome é mantido exatamente como vem na base (a equivalência entre bases
    fica em dados.yaml, não aqui).
    """
    categories_by_id: Dict[int, str] = {}
    category_id_map: IdMap = {}

    for new_id, category in enumerate(sorted(categories, key=lambda item: item['id']), start=1):
        categories_by_id[new_id] = category['name']
        category_id_map[category['id']] = new_id

    return categories_by_id, category_id_map


def _sorted_images(images: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Imagens em ordem crescente de id: é essa ordem que define os novos ids (1, 2, 3...).

    Fica num só lugar para que _extract_images e extract_file_names nunca
    atribuam ids diferentes à mesma imagem.
    """
    return sorted(images, key=lambda item: item['id'])


def _extract_images(images: List[Dict[str, Any]]) -> Tuple[Dict[int, Dict[str, Any]], IdMap]:
    """images -> {novo_id: {'width', 'height'}} e mapa {id_original: novo_id}.

    'id' e 'file_name' saem da estrutura padrão (o id vira a própria chave).
    """
    images_by_id: Dict[int, Dict[str, Any]] = {}
    image_id_map: IdMap = {}

    for new_id, image in enumerate(_sorted_images(images), start=1):
        images_by_id[new_id] = {
            'width': image.get('width'),
            'height': image.get('height'),
        }
        image_id_map[image['id']] = new_id

    return images_by_id, image_id_map


def _warn_broken_references(reason: str, annotation_ids: List[Any]) -> None:
    """Um único aviso por tipo de referência quebrada, em vez de um por anotação."""
    if annotation_ids:
        logger.warning(
            '%d anotação(ões) com %s (primeiros ids: %s)',
            len(annotation_ids),
            reason,
            annotation_ids[:5],
        )


def _extract_annotations(
    annotations: List[Dict[str, Any]],
    categories_by_id: Dict[int, str],
    category_id_map: IdMap,
    image_id_map: IdMap,
) -> Dict[int, Dict[str, Any]]:
    """annotations -> {novo_id: {'image_id', 'bbox', 'area', 'classe'}}.

    - 'category_id' vira 'classe' (nome da classe), via category_id_map.
    - 'image_id' é traduzido via image_id_map.
    - O 'id' original sai (vira a chave sequencial).
    - Referência inexistente -> None + UM aviso por tipo (com a contagem e os
      primeiros ids); a anotação NÃO é descartada.
    """
    annotations_by_id: Dict[int, Dict[str, Any]] = {}
    missing_category_ids: List[Any] = []
    missing_image_ids: List[Any] = []

    for new_id, annotation in enumerate(sorted(annotations, key=lambda item: item['id']), start=1):
        mapped_category_id = category_id_map.get(annotation.get('category_id'))
        mapped_image_id = image_id_map.get(annotation.get('image_id'))

        if mapped_category_id is None:
            missing_category_ids.append(annotation.get('id'))
        if mapped_image_id is None:
            missing_image_ids.append(annotation.get('id'))

        bbox = annotation.get('bbox')
        annotations_by_id[new_id] = {
            'image_id': mapped_image_id,
            'bbox': list(bbox) if bbox is not None else None,
            'area': annotation.get('area'),
            'classe': categories_by_id.get(mapped_category_id) if mapped_category_id is not None else None,
        }

    _warn_broken_references('category_id inexistente em categories', missing_category_ids)
    _warn_broken_references('image_id inexistente em images', missing_image_ids)
    return annotations_by_id


# ---------------------------------------------------------------------------
# Função mãe (orquestradora)
# ---------------------------------------------------------------------------

def normalize_coco(coco_data: Dict[str, Any]) -> Dict[str, Any]:
    """Recebe o dict COCO aberto e devolve a estrutura padrão do projeto.

    Chama as etapas em ordem (categories -> images -> annotations).
    Retorna {} se a entrada não for um dict ou se alguma das chaves
    obrigatórias faltar ou não for uma lista.
    """
    if not isinstance(coco_data, dict):
        return {}

    missing_keys = [key for key in REQUIRED_COCO_KEYS if not isinstance(coco_data.get(key), list)]
    if missing_keys:
        logger.error('COCO inválido: chaves ausentes ou que não são listas: %s', missing_keys)
        return {}

    normalized_data: Dict[str, Any] = {}

    normalized_data['categories'], category_id_map = _extract_categories(coco_data['categories'])
    normalized_data['images'], image_id_map = _extract_images(coco_data['images'])
    normalized_data['annotations'] = _extract_annotations(
        coco_data['annotations'],
        normalized_data['categories'],
        category_id_map,
        image_id_map,
    )

    return normalized_data


def extract_file_names(coco_data: Dict[str, Any]) -> Dict[int, Any]:
    """{novo_id: file_name} das imagens, com os mesmos ids de normalize_coco.

    Existe porque a estrutura padrão não guarda o 'file_name'; é a ponte entre
    o id de uma imagem e o seu arquivo, para os módulos que abrem as imagens.
    Imagem sem 'file_name' fica com None. Retorna {} se a entrada for inválida.
    """
    if not isinstance(coco_data, dict) or not isinstance(coco_data.get('images'), list):
        return {}

    return {
        new_id: image.get('file_name')
        for new_id, image in enumerate(_sorted_images(coco_data['images']), start=1)
    }


# ---------------------------------------------------------------------------
# Nova funcionalidade: exportação de bounding boxes por imagem (formato YOLO-like)
# ---------------------------------------------------------------------------

def _build_original_id_maps(coco_data: Dict[str, Any]) -> Tuple[Dict[int, str], Dict[int, int]]:
    """Constrói mapas de ID original para file_name e para novo_id sequencial.

    Retorna:
        Tuple[Dict[int, str], Dict[int, int]]:
            - original_id -> file_name (nome nativo da imagem)
            - original_id -> novo_id (id sequencial 1-based usado no projeto)
    """
    if not isinstance(coco_data, dict) or not isinstance(coco_data.get('images'), list):
        return {}, {}

    sorted_images = _sorted_images(coco_data['images'])
    original_to_filename = {image['id']: image.get('file_name', f'image_{image["id"]}') for image in sorted_images}
    original_to_new_id = {image['id']: new_id for new_id, image in enumerate(sorted_images, start=1)}

    return original_to_filename, original_to_new_id


def _get_all_image_ids_with_annotations(coco_data: Dict[str, Any]) -> set:
    """Retorna todos os image_ids que têm anotações, incluindo os que não estão em 'images'."""
    if not isinstance(coco_data, dict) or not isinstance(coco_data.get('annotations'), list):
        return set()

    return {annotation.get('image_id') for annotation in coco_data['annotations']
            if annotation.get('image_id') is not None}


def _group_annotations_by_original_image(coco_data: Dict[str, Any]) -> Dict[int, List[Dict[str, Any]]]:
    """Agrupa anotações por ID original da imagem.

    Retorna:
        Dict[int, List[Dict]]: {original_image_id: [annotation_dict, ...]}
        Cada annotation_dict contém: 'bbox', 'category_id', 'area', 'id' (original)
    """
    if not isinstance(coco_data, dict) or not isinstance(coco_data.get('annotations'), list):
        return {}

    grouped: Dict[int, List[Dict[str, Any]]] = {}
    for annotation in coco_data['annotations']:
        original_image_id = annotation.get('image_id')
        if original_image_id is not None:
            grouped.setdefault(original_image_id, []).append({
                'bbox': annotation.get('bbox'),
                'category_id': annotation.get('category_id'),
                'area': annotation.get('area'),
                'id': annotation.get('id'),
            })
    return grouped


# ---------------------------------------------------------------------------
# Mapeamento global de classes (IDs únicos across datasets)
# ---------------------------------------------------------------------------

def load_class_mapping(mapping_path: Path = CLASS_MAPPING_PATH) -> Dict[str, Dict[str, str]]:
    """Carrega o mapeamento de classes do arquivo JSON.

    Returns:
        Dict: {dataset_name: {original_class: canonical_class}}
    """
    if not mapping_path.exists():
        logger.warning(f'Arquivo de mapeamento não encontrado: {mapping_path}. Usando nomes originais.')
        return {}

    try:
        with open(mapping_path, encoding='utf-8') as f:
            data = json.load(f)
        mappings = data.get('mappings', {})
        logger.info(f'Mapeamento de classes carregado para {len(mappings)} dataset(s)')
        for ds_name, ds_mapping in mappings.items():
            logger.info(f'  {ds_name}: {len(ds_mapping)} mapeamento(s)')
        return mappings
    except Exception as e:
        logger.error(f'Erro ao carregar mapeamento de classes: {e}')
        return {}


def normalize_class_name(class_name: str, dataset_name: str, class_mapping: Dict[str, Dict[str, str]]) -> str:
    """Normaliza nome de classe usando o mapeamento do dataset.

    Args:
        class_name: Nome original da classe
        dataset_name: Nome do dataset
        class_mapping: Mapeamento carregado

    Returns:
        Nome canônico da classe (ou original se não houver mapeamento)
    """
    if dataset_name in class_mapping:
        return class_mapping[dataset_name].get(class_name, class_name)
    return class_name


def build_global_class_mapping(datasets_root: Path, class_mapping: Dict[str, Dict[str, str]]) -> Dict[str, int]:
    """Constrói mapeamento global: nome canônico -> ID único (0-based para YOLO).

    Escaneia todos os datasets válidos em datasets_root, coleta todas as classes
    (após normalização via class_mapping) e atribui IDs incrementais únicos.

    Args:
        datasets_root: Pasta raiz com datasets (cada um tem labels.json)
        class_mapping: Mapeamento dataset -> {original: canonical}

    Returns:
        Dict[str, int]: {canonical_class_name: global_class_id_0_based}
    """
    all_canonical_classes = set()

    for item in datasets_root.iterdir():
        if not item.is_dir():
            continue

        labels_json = item / 'labels.json'
        if not labels_json.is_file():
            continue

        try:
            with open(labels_json, encoding='utf-8') as f:
                coco_data = json.load(f)

            dataset_name = item.name
            for cat in coco_data.get('categories', []):
                original_name = cat['name']
                canonical_name = normalize_class_name(original_name, dataset_name, class_mapping)
                all_canonical_classes.add(canonical_name)
        except Exception as e:
            logger.warning(f'Erro ao ler {labels_json}: {e}')

    # Ordena para determinismo e atribui IDs 0-based (formato YOLO)
    sorted_classes = sorted(all_canonical_classes)
    global_mapping = {cls_name: idx for idx, cls_name in enumerate(sorted_classes)}

    logger.info(f'Mapeamento global de classes construído: {len(global_mapping)} classes únicas')
    for cls_name, cls_id in global_mapping.items():
        logger.info(f'  {cls_id}: {cls_name}')

    return global_mapping


def build_dataset_category_map(coco_data: Dict[str, Any], dataset_name: str,
                                class_mapping: Dict[str, Dict[str, str]],
                                global_class_mapping: Dict[str, int]) -> Dict[int, int]:
    """Constrói mapa: category_id original do dataset -> global_class_id.

    Args:
        coco_data: Dict COCO do dataset
        dataset_name: Nome do dataset
        class_mapping: Mapeamento dataset -> {original: canonical}
        global_class_mapping: Mapeamento global canonical_name -> global_id

    Returns:
        Dict[int, int]: {original_category_id: global_class_id}
    """
    category_map = {}
    for cat in coco_data.get('categories', []):
        original_cat_id = cat['id']
        original_name = cat['name']
        canonical_name = normalize_class_name(original_name, dataset_name, class_mapping)
        global_id = global_class_mapping.get(canonical_name)
        if global_id is not None:
            category_map[original_cat_id] = global_id
        else:
            logger.warning(f'[{dataset_name}] Classe "{original_name}" (ID {original_cat_id}) '
                          f'normalizada para "{canonical_name}" não está no mapeamento global')
    return category_map


# ---------------------------------------------------------------------------
# Detecção de anotações inválidas (formato COCO original)
# ---------------------------------------------------------------------------

def _parse_bbox_raw(bbox: Any) -> Optional[Tuple[float, float, float, float]]:
    """Parse bbox do COCO original: [x, y, w, h] -> tuple de floats ou None."""
    if not isinstance(bbox, (list, tuple)) or len(bbox) != 4:
        return None
    try:
        return tuple(float(v) for v in bbox)
    except (TypeError, ValueError):
        return None


def _get_image_dims_raw(coco_data: Dict[str, Any], image_id: int) -> Optional[Tuple[float, float]]:
    """Obtém dimensões da imagem do COCO original."""
    for img in coco_data.get('images', []):
        if img.get('id') == image_id:
            w = img.get('width')
            h = img.get('height')
            if isinstance(w, (int, float)) and isinstance(h, (int, float)) and w > 0 and h > 0:
                return float(w), float(h)
    return None


def _get_valid_class_names_raw(coco_data: Dict[str, Any]) -> set[str]:
    """Obtém nomes de classes válidas do COCO original."""
    return {cat.get('name') for cat in coco_data.get('categories', []) if cat.get('name')}


def _find_invalid_annotations_raw(coco_data: Dict[str, Any]) -> Dict[int, List[str]]:
    """
    Detecta anotações inválidas no formato COCO original.

    Returns:
        Dict[int, List[str]]: {annotation_id: [motivos]}
    """
    # Mapas para lookup rápido
    images_by_id = {img['id']: img for img in coco_data.get('images', [])}
    valid_classes = _get_valid_class_names_raw(coco_data)

    # Map category_id -> class_name
    cat_id_to_name = {cat['id']: cat['name'] for cat in coco_data.get('categories', [])}

    invalid_map: Dict[int, List[str]] = {}

    for ann in coco_data.get('annotations', []):
        ann_id = ann.get('id')
        if ann_id is None:
            continue

        bbox = _parse_bbox_raw(ann.get('bbox'))
        image_id = ann.get('image_id')
        cat_id = ann.get('category_id')
        class_name = cat_id_to_name.get(cat_id)

        reasons = []

        # 1. bbox malformado
        if bbox is None:
            reasons.append('bbox malformado')
        else:
            x, y, w, h = bbox
            # 2. largura/altura não positiva
            if w <= 0 or h <= 0:
                reasons.append('largura ou altura não positiva')

            # 3. fora dos limites da imagem
            img_dims = _get_image_dims_raw(coco_data, image_id) if image_id is not None else None
            if img_dims:
                img_w, img_h = img_dims
                if x < -BOUND_TOLERANCE_PX or y < -BOUND_TOLERANCE_PX:
                    reasons.append('coordenada negativa')
                if x + w > img_w + BOUND_TOLERANCE_PX or y + h > img_h + BOUND_TOLERANCE_PX:
                    reasons.append('fora dos limites')

        # 4. classe inexistente
        if class_name not in valid_classes:
            reasons.append('classe inexistente')

        if reasons:
            invalid_map[ann_id] = reasons

    return invalid_map


def _draw_invalid_visualization(
    image_path: Path,
    output_path: Path,
    annotations: List[Dict],
    invalid_details: Dict[int, List[str]],
    cat_id_to_name: Dict[int, str],
    image_id: int,
    image_dims: Tuple[int, int],
) -> bool:
    """
    Desenha visualização de uma imagem com anotações inválidas.
    Retorna True se salvou com sucesso.
    """
    try:
        import cv2
    except ImportError:
        logger.debug('OpenCV não disponível, pulando visualização')
        return False

    # Carregar imagem
    image = cv2.imread(str(image_path))
    if image is None:
        return False

    # Cores (BGR)
    COLORS = {
        'valid': (0, 255, 0),        # Verde
        'invalid_neg': (255, 0, 0),   # Azul - coordenada negativa
        'invalid_oob': (0, 0, 255),   # Vermelho - fora dos limites
        'invalid_other': (0, 255, 255), # Amarelo - outros
        'text_bg': (0, 0, 0),
        'text_fg': (255, 255, 255),
    }

    vis = image.copy()
    img_h, img_w = image.shape[:2]

    for ann in annotations:
        ann_id = ann.get('id')
        bbox = ann.get('bbox')
        cat_id = ann.get('category_id')

        if not bbox or len(bbox) != 4:
            continue

        x, y, w, h = map(int, bbox)
        x2, y2 = x + w, y + h

        # Determinar cor baseada na validade
        if ann_id in invalid_details:
            reasons = invalid_details[ann_id]
            if 'coordenada negativa' in reasons:
                color = COLORS['invalid_neg']
                label = f'ID:{ann_id} NEG'
            elif 'fora dos limites' in reasons:
                color = COLORS['invalid_oob']
                label = f'ID:{ann_id} OOB'
            else:
                color = COLORS['invalid_other']
                label = f'ID:{ann_id} INV'
        else:
            color = COLORS['valid']
            label = f'ID:{ann_id} OK'

        # Desenhar retângulo
        cv2.rectangle(vis, (x, y), (x2, y2), color, 2)

        # Label
        class_name = cat_id_to_name.get(cat_id, f'cat_{cat_id}')
        text = f'{label} {class_name}'
        (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        cv2.rectangle(vis, (x, y - th - 4), (x + tw, y), COLORS['text_bg'], -1)
        cv2.putText(vis, text, (x, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS['text_fg'], 1)

    # Info da imagem
    info_text = f'Image ID: {image_id} | {img_w}x{img_h}'
    (tw, th), _ = cv2.getTextSize(info_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
    cv2.rectangle(vis, (10, 10), (20 + tw, 10 + th + 10), COLORS['text_bg'], -1)
    cv2.putText(vis, info_text, (15, 10 + th + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLORS['text_fg'], 2)

    # Salvar
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), vis)
    return True


def export_instance_coordinates_by_image(
    coco_data: Dict[str, Any],
    output_dir: str | Path = 'labels',
    dataset_prefix: str = 'dataset1',
    excluded_image_ids: Optional[Iterable[int]] = None,
    dataset_name: Optional[str] = None,
    global_class_mapping: Optional[Dict[str, int]] = None,
    dataset_category_map: Optional[Dict[int, int]] = None,
    # Visualização de anotações inválidas
    viz_output_dir: Optional[str | Path] = None,
    viz_enabled: bool = False,
) -> Dict[str, Any]:
    """Exporta coordenadas de bounding boxes agrupadas por imagem para arquivos .txt (formato YOLO).

    Para cada imagem que tenha anotações, cria um arquivo .txt em `output_dir` contendo
    uma linha por instância (anotação) com: `class_id x y w h` (coordenadas COCO em pixels).

    Formato do nome do arquivo: `{dataset_prefix}_{nome_nativo}.txt`
    Exemplo: `parasitobank_parasiteField100.txt`

    Args:
        coco_data: Dict COCO já carregado (com chaves 'images', 'annotations').
        output_dir: Diretório de saída para os arquivos .txt (padrão: 'labels').
        dataset_prefix: Prefixo para o nome dos arquivos (padrão: 'dataset1').
        excluded_image_ids: IDs de imagens cujas anotações devem ser ignoradas.
        dataset_name: Nome do dataset (para logs e mapeamento de classes).
        global_class_mapping: Mapeamento global canonical_name -> global_class_id (0-based).
        dataset_category_map: Mapeamento original_category_id -> global_class_id para este dataset.
        viz_output_dir: Diretório para salvar visualizações de anotações inválidas (opcional).
        viz_enabled: Se True, gera visualização para imagens com anotações inválidas.

    Returns:
        Dict com estatísticas da exportação.
    """
    if not isinstance(coco_data, dict):
        logger.error('coco_data inválido: não é um dict')
        return {
            'total_images_in_json': 0,
            'images_with_annotations': 0,
            'total_instances_exported': 0,
            'output_dir': str(output_dir),
            'files_created': [],
            'skipped_images': [],
            'missing_image_entries': [],
        }

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Mapas de ID original a partir do JSON 'images'
    original_to_filename, _ = _build_original_id_maps(coco_data)
    annotations_by_image = _group_annotations_by_original_image(coco_data)

    # Todos os image_ids que têm anotações (incluindo os ausentes em 'images')
    all_annotated_image_ids = _get_all_image_ids_with_annotations(coco_data)

    # IDs referenciados nas anotações mas ausentes no JSON 'images'
    missing_image_entries = sorted(all_annotated_image_ids - set(original_to_filename.keys()))

    # Conjunto de imagens excluidas (para pular suas anotações)
    excluded_ids = set(excluded_image_ids) if excluded_image_ids else set()

    # --- Visualização de anotações inválidas ---
    invalid_annotations_map: Dict[int, List[str]] = {}
    images_with_invalid: set[int] = set()
    viz_saved_count = 0

    if viz_enabled:
        # Detectar anotações inválidas uma vez no início
        invalid_annotations_map = _find_invalid_annotations_raw(coco_data)
        # Identificar quais imagens têm anotações inválidas
        for ann_id, reasons in invalid_annotations_map.items():
            # Encontrar image_id desta anotação
            for ann in coco_data.get('annotations', []):
                if ann.get('id') == ann_id:
                    img_id = ann.get('image_id')
                    if img_id is not None:
                        images_with_invalid.add(img_id)
                    break
        logger.info(f'Visualização ativada: {len(invalid_annotations_map)} anotações inválidas em {len(images_with_invalid)} imagens')

    # Mapa category_id -> class_name (original COCO) para labels
    cat_id_to_name = {cat['id']: cat['name'] for cat in coco_data.get('categories', [])}

    # Mapa reverso: global_class_id -> canonical_class_name (para normalização de nomes)
    canonical_by_global_id = {}
    if global_class_mapping:
        canonical_by_global_id = {v: k for k, v in global_class_mapping.items()}

    files_created: List[str] = []
    total_instances_exported = 0
    skipped_images: List[int] = []
    excluded_instances: List[int] = []

    # Diretório de imagens para fallback
    images_dir = Path(coco_data.get('images_dir', '')) if isinstance(coco_data.get('images_dir'), str) else None

    for original_image_id in sorted(all_annotated_image_ids):
        annotations = annotations_by_image.get(original_image_id, [])

        # Filtrar apenas anotações com bbox válido
        valid_annotations = [
            ann for ann in annotations
            if isinstance(ann.get('bbox'), (list, tuple)) and len(ann['bbox']) == 4
        ]

        if not valid_annotations:
            skipped_images.append(original_image_id)
            continue

        # Pular imagens excluidas (não exportar suas anotações)
        if original_image_id in excluded_ids:
            for ann in valid_annotations:
                excluded_instances.append(ann['id'])
            logger.info(
                'Imagem %d excluída - %d anotações ignoradas',
                original_image_id, len(valid_annotations)
            )
            continue

        # Determinar o nome base para o arquivo de saída
        filename = original_to_filename.get(original_image_id)
        if filename:
            base_name = Path(filename).stem
        elif images_dir and images_dir.exists():
            candidate = images_dir / f'parasiteField{original_image_id}.jpg'
            if candidate.exists():
                base_name = candidate.stem
            else:
                base_name = f'image_{original_image_id}'
        else:
            base_name = f'image_{original_image_id}'

        # Determinar classe dominante CANÔNICA para normalização do nome
        class_counts = {}
        for ann in valid_annotations:
            original_cat_id = ann.get('category_id')
            # Usar nome canônico via dataset_category_map + global_class_mapping
            if dataset_category_map and original_cat_id in dataset_category_map:
                global_id = dataset_category_map[original_cat_id]
                canonical_name = canonical_by_global_id.get(global_id)
                if canonical_name:
                    class_counts[canonical_name] = class_counts.get(canonical_name, 0) + 1
            else:
                # Fallback para nome original COCO
                class_name = cat_id_to_name.get(original_cat_id)
                if class_name:
                    class_counts[class_name] = class_counts.get(class_name, 0) + 1

        dominant_class = max(class_counts, key=class_counts.get) if class_counts else None

        # Normalizar nome do arquivo para formato YOLO compatível
        normalized_base_name = normalize_filename(base_name, dataset_prefix, dominant_class)
        output_filename = f'{normalized_base_name}.txt'
        output_file = output_path / output_filename

        # Escrever uma linha por instância: class_id x y w h (formato YOLO)
        with open(output_file, 'w', encoding='utf-8') as f:
            for ann in valid_annotations:
                bbox = ann['bbox']
                original_cat_id = ann.get('category_id')

                # Determinar global_class_id
                if dataset_category_map and original_cat_id in dataset_category_map:
                    global_class_id = dataset_category_map[original_cat_id]
                else:
                    logger.warning(f'Categoria ID {original_cat_id} não mapeada para global ID, usando -1')
                    global_class_id = -1

                # Formato YOLO: class_id x_center y_center width height (em pixels absoluto aqui)
                # Nota: YOLO padrão usa normalizado [0,1], mas mantemos pixels para compatibilidade
                line = f'{global_class_id} {bbox[0]} {bbox[1]} {bbox[2]} {bbox[3]}\n'
                f.write(line)
                total_instances_exported += 1

        files_created.append(str(output_file))

        # --- Visualização de anotações inválidas para esta imagem ---
        if viz_enabled and original_image_id in images_with_invalid:
            # Determinar caminho da imagem
            filename = original_to_filename.get(original_image_id)
            image_path = None
            if filename:
                image_path = images_dir / filename if images_dir else Path(filename)
            elif images_dir and images_dir.exists():
                candidate = images_dir / f'parasiteField{original_image_id}.jpg'
                if candidate.exists():
                    image_path = candidate

            if image_path and image_path.exists():
                # Obter dimensões da imagem
                img_dims = _get_image_dims_raw(coco_data, original_image_id)
                if img_dims:
                    img_w, img_h = img_dims

                    # Filtrar anotações inválidas desta imagem
                    img_invalid_details = {}
                    img_invalid_annotations = []  # Lista de (ann_id, bbox, outside_pct)
                    for ann_id, reasons in invalid_annotations_map.items():
                        # Verificar se esta anotação pertence a esta imagem
                        for ann in coco_data.get('annotations', []):
                            if ann.get('id') == ann_id and ann.get('image_id') == original_image_id:
                                img_invalid_details[ann_id] = reasons
                                bbox = _parse_bbox_raw(ann.get('bbox'))
                                if bbox:
                                    outside_pct = _calculate_bbox_outside_percentage(bbox, img_w, img_h)
                                    img_invalid_annotations.append((ann_id, bbox, outside_pct))
                                break

                    # Determinar a pior porcentagem fora para categorizar a imagem
                    max_outside_pct = 0.0
                    for _, _, pct in img_invalid_annotations:
                        if pct > max_outside_pct:
                            max_outside_pct = pct

                    category_folder = _get_viz_category_folder(max_outside_pct)

                    # Desenhar visualização com TODAS as anotações da imagem
                    all_anns = annotations_by_image.get(original_image_id, [])
                    # Usar nome normalizado para visualização também
                    viz_filename = f'{normalized_base_name}_invalid.jpg'
                    # Salvar na subpasta da categoria
                    base_viz_dir = Path(viz_output_dir) if viz_output_dir else output_path / 'viz'
                    viz_path = base_viz_dir / category_folder / viz_filename

                    if _draw_invalid_visualization(
                        image_path=image_path,
                        output_path=viz_path,
                        annotations=all_anns,
                        invalid_details=img_invalid_details,
                        cat_id_to_name=cat_id_to_name,
                        image_id=original_image_id,
                        image_dims=(int(img_w), int(img_h)),
                    ):
                        viz_saved_count += 1

    result = {
        'total_images_in_json': len(original_to_filename),
        'images_with_annotations': len(files_created),
        'total_instances_exported': total_instances_exported,
        'output_dir': str(output_path),
        'files_created': files_created,
        'skipped_images': skipped_images,
        'missing_image_entries': missing_image_entries,
        'excluded_image_ids': sorted(excluded_ids),
        'excluded_instances': excluded_instances,
        # Visualização
        'viz_enabled': viz_enabled,
        'viz_output_dir': str(viz_output_dir) if viz_output_dir else None,
        'viz_invalid_annotations_count': len(invalid_annotations_map),
        'viz_images_with_invalid_count': len(images_with_invalid),
        'viz_images_saved': viz_saved_count,
    }

    if missing_image_entries:
        logger.warning(
            'Encontradas anotações referenciando %d imagem(ns) ausente(s) no JSON "images": %s',
            len(missing_image_entries), missing_image_entries[:10]
        )

    logger.info(
        'Exportação concluída: %d imagens com anotações, %d instâncias exportadas para %s',
        result['images_with_annotations'],
        result['total_instances_exported'],
        output_path,
    )

    return result


# ---------------------------------------------------------------------------
# Execução de teste / visualização (a abertura do arquivo é só da demonstração)
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    import json
    import sys

    dataset_path = sys.argv[1] if len(sys.argv) > 1 else 'ParasitoBank.json'
    with open(dataset_path, encoding='utf-8') as file:
        coco_data = json.load(file)

    print(coco_data['images'][0].keys())
    print(normalize_coco(coco_data))