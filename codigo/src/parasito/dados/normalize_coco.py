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
"""

import logging
from typing import Any, Dict, List, Tuple

logger = logging.getLogger(__name__)

# Chaves obrigatórias do COCO (usadas para validar a entrada).
# A ordem de processamento está em normalize_coco: 'annotations' depende dos
# mapas de id de 'categories' e 'images'.
REQUIRED_COCO_KEYS = ('categories', 'images', 'annotations')

# Tipos de retorno das funções de etapa
IdMap = Dict[int, int]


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