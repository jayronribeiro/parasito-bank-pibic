"""Orquestrador do diagnóstico do dataset Parasito Bank (ponto 2.1 do plano).

Junta as três partes já implementadas:
- informações base (`contador_info_base.count_basic_info`)
- análise de imagens (`analise_imgs_2.diagnose_images`)
- análise do dataset (`analise_classes.diagnose_dataset`)

A saída tem exatamente as quatro chaves da ficha de diagnóstico:

    {
      'informações base':    {...},
      'análise geral':       {...},
      'análise por classe':  {...},
      'imagens':             {...},
      'exclusões':           {'classes': {'classes excluidas': [...]},
                              'imagens': {'imagens excluidas': [...]}},
    }

(Nota: o módulo em si não cria chaves extras além dessas; qualquer chave
adicional vem diretamente das funções chamadas.)

Decisões de projeto
- `analise_imgs_2.diagnose_images` devolve os dois fragmentos (`'imagens'` e
  `'exclusoes'`). Este módulo separa os dois: `'imagens'` entra no nível de
  topo e `'exclusoes'` vai para a seção `'exclusões'` junto com as exclusões
  de classes (quando existirem).
- As exclusões de imagens apuradas em `analise_imgs_2` são repassadas a
  `analise_classes.diagnose_dataset`, para que os cálculos pós-limpeza reflitam
  as imagens removidas.
- Este módulo não lê arquivos nem faz cálculos estatísticos próprios: apenas
  valida entradas mínimas, chama as etapas e monta o dicionário final.
"""

from __future__ import annotations

import argparse
import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from .analise_classes import diagnose_dataset
from .analise_imagens import QualityCriterion, diagnose_images, get_excluded_image_ids
from .contador_info_base import count_basic_info
from .normalize_coco import (
    normalize_coco,
    extract_file_names,
    export_instance_coordinates_by_image,
    load_class_mapping,
    normalize_class_name,
    build_global_class_mapping,
    build_dataset_category_map,
)

logger = logging.getLogger(__name__)

# Chaves de saída --------------------------------------------------------------
KEY_ROOT_EXCLUSIONS = 'exclusões'
KEY_CLASS_EXCLUSIONS = 'classes'
KEY_EXCLUDED_CLASSES = 'classes excluidas'

KEY_BASIC_INFO = 'informações base'
KEY_GENERAL_ANALYSIS = 'análise geral'
KEY_CLASS_ANALYSIS = 'análise por classe'
KEY_IMAGES_ANALYSIS = 'imagens'

DIAGNOSIS_OUTPUT_KEYS = (
    KEY_BASIC_INFO,
    KEY_GENERAL_ANALYSIS,
    KEY_CLASS_ANALYSIS,
    KEY_IMAGES_ANALYSIS,
    KEY_ROOT_EXCLUSIONS,
)


@dataclass(frozen=True)
class DiagnosisConfig:
    """Parâmetros opcionais da execução do diagnóstico."""

    images_dir: Optional[str | Path] = None
    low_quality_criteria: Optional[Iterable[Tuple[str, QualityCriterion]]] = None


def _extract_excluded_classes(class_diagnosis: Any) -> List[Any]:
    """Extrai classes marcadas com 'incluir' == False, se esse campo existir."""
    if not isinstance(class_diagnosis, dict):
        return []

    excluded_classes: List[Any] = []
    for class_name, class_info in class_diagnosis.items():
        if isinstance(class_info, dict) and class_info.get('incluir') is False:
            excluded_classes.append(class_name)
    return excluded_classes


def _build_exclusions(
    class_diagnosis: Dict[str, Any],
    image_diagnosis: Dict[str, Any],
    general_analysis: Optional[Dict[str, Any]] = None,
) -> Dict[str, Dict[str, List[Any]]]:
    """Monta a seção 'exclusões' combinando classes, imagens e anotações em imagens excluidas."""
    exclusions: Dict[str, Dict[str, List[Any]]] = {}

    excluded_classes = _extract_excluded_classes(class_diagnosis)
    if excluded_classes:
        exclusions[KEY_CLASS_EXCLUSIONS] = {KEY_EXCLUDED_CLASSES: excluded_classes}

    exclusions_section = image_diagnosis.get('exclusoes')
    if isinstance(exclusions_section, dict):
        for section_key, section_value in exclusions_section.items():
            if isinstance(section_value, dict):
                exclusions[section_key] = dict(section_value)

    # Adiciona anotações em imagens excluidas (vem da análise geral)
    if general_analysis:
        anns_on_excluded = general_analysis.get('lista_anotações_em_imagens_excluidas')
        if anns_on_excluded:
            exclusions['anotações'] = {'anotações em imagens excluidas': anns_on_excluded}

    return exclusions


def _run_diagnosis(
    normalized_data: Dict[str, Any],
    file_names_by_id: Optional[Dict[Any, Any]],
    config: DiagnosisConfig,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """Executa as três frentes do diagnóstico e devolve seus resultados."""
    basic_info = count_basic_info(normalized_data)

    image_diagnosis: Dict[str, Any] = {}
    excluded_image_ids: List[Any] = []
    if isinstance(file_names_by_id, dict):
        image_diagnosis = diagnose_images(
            normalized_data,
            file_names_by_id,
            images_dir=config.images_dir,
            low_quality_criteria=config.low_quality_criteria,
        )
        excluded_image_ids = get_excluded_image_ids(image_diagnosis)
    else:
        logger.warning(
            'file_names_by_id não informado ou inválido; diagnóstico de imagens ignorado.'
        )

    dataset_diagnosis = diagnose_dataset(
        normalized_data,
        excluded_image_ids=excluded_image_ids or None,
    )

    return (
        basic_info,
        dataset_diagnosis.get('analise_geral', {}),
        dataset_diagnosis.get('analise_por_classe', {}),
        image_diagnosis,
    )


def _build_output(
    basic_info: Dict[str, Any],
    general_analysis: Dict[str, Any],
    class_analysis: Dict[str, Any],
    image_diagnosis: Dict[str, Any],
) -> Dict[str, Any]:
    """Monta o dicionário final com as chaves esperadas pela ficha."""
    stage_outputs: Dict[str, Any] = {
        KEY_BASIC_INFO: basic_info,
        KEY_GENERAL_ANALYSIS: general_analysis,
        KEY_CLASS_ANALYSIS: class_analysis,
        KEY_IMAGES_ANALYSIS: image_diagnosis.get('imagens', {}),
        KEY_ROOT_EXCLUSIONS: _build_exclusions(class_analysis, image_diagnosis, general_analysis),
    }

    pipeline_stages: Tuple[Tuple[str, Callable[[], Any]], ...] = tuple(
        (stage_key, lambda value=stage_outputs[stage_key]: value)
        for stage_key in DIAGNOSIS_OUTPUT_KEYS
    )

    output: Dict[str, Any] = {}
    for stage_key, stage_fn in pipeline_stages:
        output[stage_key] = stage_fn()
    return output


def orchestrate_diagnosis(
    normalized_data: Dict[str, Any],
    file_names_by_id: Optional[Dict[Any, Any]] = None,
    images_dir: Optional[str | Path] = None,
    low_quality_criteria: Optional[Iterable[Tuple[str, QualityCriterion]]] = None,
) -> Dict[str, Any]:
    """Executa o diagnóstico completo a partir da estrutura padrão.

    Retorna {} se `normalized_data` não for um dicionário válido.
    """
    if not isinstance(normalized_data, dict) or not normalized_data:
        logger.error('Estrutura normalizada inválida ou vazia.')
        return {}

    config = DiagnosisConfig(
        images_dir=images_dir,
        low_quality_criteria=low_quality_criteria,
    )
    basic_info, general_analysis, class_analysis, image_diagnosis = _run_diagnosis(
        normalized_data,
        file_names_by_id,
        config,
    )
    return _build_output(
        basic_info,
        general_analysis,
        class_analysis,
        image_diagnosis,
    )


def _default_dataset_path() -> Path:
    project_root = Path(__file__).resolve().parents[3]  # .../parasito-bank
    return project_root / 'datasets' / 'Chula-ParasiteEgg-11' / 'labels.json'


def _parse_cli_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    arg_parser = argparse.ArgumentParser(description='Executa o diagnóstico do dataset.')
    arg_parser.add_argument(
        'dataset_json',
        nargs='?',
        default=str(_default_dataset_path()),
        help='Caminho para o JSON no formato COCO.',
    )
    arg_parser.add_argument(
        '--images-dir',
        default='/home/jwksjsjs/parasito-bank/datasets/Chula-ParasiteEgg-11/data',
        help='Diretório base contendo as imagens.',
    )
    return arg_parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    parsed_args = _parse_cli_args(argv)

    with open(parsed_args.dataset_json, encoding='utf-8') as file:
        coco_data = json.load(file)

    normalized_data = normalize_coco(coco_data)
    file_names_by_id = extract_file_names(coco_data)

    diagnosis_result = orchestrate_diagnosis(
        normalized_data,
        file_names_by_id=file_names_by_id,
        images_dir=parsed_args.images_dir,
    )
    print(json.dumps(diagnosis_result, ensure_ascii=False, indent=2))

    # --- Exportação automática de labels (independente de warnings) ---
    labels_output_dir = Path(parsed_args.dataset_json).parent / 'labels'
    coco_data['images_dir'] = parsed_args.images_dir

    # Obter IDs de imagens excluidas da seção exclusões (raiz do resultado)
    exclusoes = diagnosis_result.get('exclusões', {})
    excluded_image_ids = exclusoes.get('imagens', {}).get('imagens excluidas', [])

    # Carrega mapeamento de classes e constrói mapeamento global
    class_mapping = load_class_mapping()
    datasets_root = Path(parsed_args.dataset_json).parents[1]  # datasets/
    global_class_mapping = build_global_class_mapping(datasets_root, class_mapping)

    # Constrói mapa category_id original -> global_class_id para este dataset
    dataset_name = Path(parsed_args.dataset_json).parent.name
    dataset_category_map = build_dataset_category_map(
        coco_data, dataset_name, class_mapping, global_class_mapping
    )

    export_result = export_instance_coordinates_by_image(
        coco_data,
        output_dir=labels_output_dir,
        dataset_prefix='Chula-ParasiteEgg-11',
        excluded_image_ids=excluded_image_ids,
        dataset_name=dataset_name,
        global_class_mapping=global_class_mapping,
        dataset_category_map=dataset_category_map,
    )
    logger.info(
        'Labels exportados: %d arquivos, %d instâncias em %s',
        export_result['images_with_annotations'],
        export_result['total_instances_exported'],
        labels_output_dir
    )
    if export_result['missing_image_entries']:
        logger.warning(
            'Anotações referenciam %d imagem(ns) ausente(s) no JSON: %s',
            len(export_result['missing_image_entries']),
            export_result['missing_image_entries']
        )
    if export_result['excluded_instances']:
        logger.warning(
            '%d anotações em %d imagem(ns) excluidas ignoradas na exportação: %s',
            len(export_result['excluded_instances']),
            len(export_result['excluded_image_ids']),
            export_result['excluded_instances'][:10]
        )
    # ----------------------------------------------------------------

    return 0


if __name__ == '__main__':
    raise SystemExit(main())