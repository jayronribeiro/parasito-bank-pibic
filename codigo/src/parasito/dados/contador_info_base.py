"""Contagem básica da estrutura padrão do projeto Parasito Bank
(bloco "informações base" da ficha de diagnóstico: pontos 1.3 e 2.1).

Entrada : dict gerado por normalize_coco.normalize_coco (ou por qualquer
          extrator que devolva a mesma estrutura):

    {'categories': {id: nome}, 'images': {id: {...}}, 'annotations': {id: {...}}}

Saída   : dict plano com os campos da ficha, já com os nomes usados no projeto:

    {
      'numero_de_imagens':    779,
      'numero_de_classes':    13,
      'numero_de_instancias': 1620,
      'numero_de_laminas':    'não informado',
    }

O dict de saída é entregue ao orquestrador de camada superior, que o acopla
ao dict geral do dataset (este módulo não conhece esse dict superior).

Decisões de projeto
- Cada contagem é uma função independente, registrada na tupla COUNTERS.
  Para excluir uma contagem (por exemplo, lâminas) basta apagar a sua linha
  em COUNTERS e a sua função; nada mais depende dela.
- As contagens são sobre o dado BRUTO. 'Instâncias' = total de anotações,
  inclusive as com referência quebrada (None); decidir o que é inválido é
  tarefa de 2.1/2.2, não daqui.
- Lâminas: a estrutura padrão atual não guarda o nome do arquivo nem qualquer
  identificador de lâmina, então o número não pode ser deduzido dela. A função
  tenta ler um campo opcional por imagem (SLIDE_KEYS); se não existir,
  devolve 'não informado', como manda a ficha (nunca deixar em branco).
- O dict de entrada não é modificado.
"""

import logging
from typing import Any, Callable, Dict, Tuple, Union

logger = logging.getLogger(__name__)

# Valor padrão da ficha quando a base não informa o dado.
NOT_PROVIDED = 'não informado'

# Campos opcionais, dentro de cada imagem, que identificam a lâmina de origem.
SLIDE_KEYS = ('lamina', 'slide')

# Chaves que a estrutura padrão precisa ter para ser contada.
REQUIRED_KEYS = ('categories', 'images', 'annotations')

CountValue = Union[int, str]


# ---------------------------------------------------------------------------
# Contagens: uma função por campo da ficha
# ---------------------------------------------------------------------------

def _count_images(normalized_data: Dict[str, Any]) -> int:
    """Número de imagens = itens em 'images'."""
    return len(normalized_data['images'])


def _count_categories(normalized_data: Dict[str, Any]) -> int:
    """Número de classes = itens em 'categories'."""
    return len(normalized_data['categories'])


def _count_instances(normalized_data: Dict[str, Any]) -> int:
    """Número de instâncias (total) = itens em 'annotations'."""
    return len(normalized_data['annotations'])


def _count_slides(normalized_data: Dict[str, Any]) -> CountValue:
    """Número de lâminas distintas, se as imagens trouxerem esse dado.

    Procura, em cada imagem, o primeiro campo de SLIDE_KEYS preenchido.
    Se nenhuma imagem tiver o dado, devolve 'não informado'.
    (Função desacoplada: pode ser removida junto com a sua linha em COUNTERS.)
    """
    slides = set()

    for image in normalized_data['images'].values():
        for slide_key in SLIDE_KEYS:
            slide_value = image.get(slide_key)
            if slide_value is not None:
                slides.add(slide_value)
                break

    return len(slides) if slides else NOT_PROVIDED


# Registro das contagens: (nome do campo na saída, função).
# Para excluir uma contagem, apague a sua linha e a sua função.
COUNTERS: Tuple[Tuple[str, Callable[[Dict[str, Any]], CountValue]], ...] = (
    ('numero_de_imagens',    _count_images),
    ('numero_de_classes',    _count_categories),
    ('numero_de_instancias', _count_instances),
    ('numero_de_laminas',    _count_slides),
)


# ---------------------------------------------------------------------------
# Função mãe
# ---------------------------------------------------------------------------

def count_basic_info(normalized_data: Dict[str, Any]) -> Dict[str, CountValue]:
    """Recebe a estrutura padrão e devolve o dict com as contagens.

    Retorna {} se a entrada não for um dict ou se faltar alguma das chaves
    obrigatórias (ou se elas não forem dicts).
    """
    if not isinstance(normalized_data, dict):
        return {}

    invalid_keys = [required_key for required_key in REQUIRED_KEYS if not isinstance(normalized_data.get(required_key), dict)]
    if invalid_keys:
        logger.error('Estrutura padrão inválida: chaves ausentes ou que não são dict: %s', invalid_keys)
        return {}

    return {field_name: counter_fn(normalized_data) for field_name, counter_fn in COUNTERS}


# ---------------------------------------------------------------------------
# Execução de teste / visualização (a abertura do arquivo é só da demonstração)
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    import json
    import sys

    from normalize_coco import normalize_coco

    dataset_path = sys.argv[1] if len(sys.argv) > 1 else 'ParasitoBank.json'
    with open(dataset_path, encoding='utf-8') as file:
        coco_data = json.load(file)

    # Simula o orquestrador de camada superior: acopla cada resultado ao dict geral.
    dataset = {}
    normalized_data = normalize_coco(coco_data)
    dataset['informacoes_base'] = count_basic_info(normalized_data)

    print(dataset)