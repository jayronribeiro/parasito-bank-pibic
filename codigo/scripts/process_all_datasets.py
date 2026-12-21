#!/usr/bin/env python
"""Processa todos os datasets em datasets/ que seguem a estrutura padrão:
- data/          -> pasta com imagens
- labels.json    -> anotações no formato COCO

Gera pasta labels/ com arquivos .txt (formato YOLO: class_id x y w h por linha).

IDs de classes são GLOBAIS e únicos across all datasets (baseado em class_mapping.json).
"""

import sys
import json
import logging
from pathlib import Path
from typing import Optional, Dict

# Adiciona codigo ao path para importar módulos (src é subpacote de codigo)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.dados.normalize_coco import (
    export_instance_coordinates_by_image,
    load_class_mapping,
    normalize_class_name,
    build_global_class_mapping,
    build_dataset_category_map,
)

# ================dados=============================================================
# CONFIGURAÇÃO DE LOGS - Facilmente desacoplável alterando LOG_PREFIX ou
# comentando a linha de basicConfig abaixo
# =============================================================================
LOG_PREFIX = '[DATASET_LABELS]'  # Prefixo para filtrar/remover logs facilmente
LOG_LEVEL = logging.INFO
LOG_FORMAT = f'%(levelname)s: {LOG_PREFIX} %(message)s'

logging.basicConfig(level=LOG_LEVEL, format=LOG_FORMAT)
logger = logging.getLogger(__name__)


def _log_info(msg: str) -> None:
    """Log info com prefixo padronizado (desacoplável)."""
    logger.info(msg)


def _log_warning(msg: str) -> None:
    """Log warning com prefixo padronizado (desacoplável)."""
    logger.warning(msg)


def _log_error(msg: str) -> None:
    """Log error com prefixo padronizado (desacoplável)."""
    logger.error(msg)


def _log_debug(msg: str) -> None:
    """Log debug com prefixo padronizado (desacoplável)."""
    logger.debug(msg)


def find_datasets(datasets_root: Path) -> list[Path]:
    """Encontra pastas de dataset válidas em datasets_root.

    Critério: pasta contendo 'data/' (diretório) e 'labels.json' (arquivo).

    Returns:
        Lista de Paths para as pastas de dataset válidas.
    """
    valid_datasets = []

    for item in datasets_root.iterdir():
        if not item.is_dir():
            continue

        data_dir = item / 'data'
        labels_json = item / 'labels.json'

        if data_dir.is_dir() and labels_json.is_file():
            valid_datasets.append(item)
            _log_info(f'Dataset válido encontrado: {item.name}')
        else:
            missing = []
            if not data_dir.is_dir():
                missing.append('data/')
            if not labels_json.is_file():
                missing.append('labels.json')
            _log_debug(f'Ignorando {item.name}: faltando {", ".join(missing)}')

    return valid_datasets


def _ensure_labels_dir(labels_output_dir: Path, dataset_name: str) -> bool:
    """Garante que a pasta labels/ existe, criando se necessário.

    Args:
        labels_output_dir: Caminho para a pasta labels/
        dataset_name: Nome do dataset (para logs)

    Returns:
        True se a pasta existe/foi criada, False se falhou.
    """
    _log_info(f'[{dataset_name}] Tentando criar/verificar pasta de labels: {labels_output_dir}')

    try:
        labels_output_dir.mkdir(parents=True, exist_ok=True)
        if labels_output_dir.is_dir():
            _log_info(f'[{dataset_name}] ✓ Pasta de labels pronta: {labels_output_dir}')
            return True
        else:
            _log_warning(f'[{dataset_name}] ⚠ Caminho existe mas não é diretório: {labels_output_dir}')
            return False
    except PermissionError as e:
        _log_error(f'[{dataset_name}] ✗ PERMISSÃO NEGADA ao criar pasta labels: {labels_output_dir} - {e}')
        return False
    except OSError as e:
        _log_error(f'[{dataset_name}] ✗ ERRO DE SISTEMA ao criar pasta labels: {labels_output_dir} - {e}')
        return False
    except Exception as e:
        _log_error(f'[{dataset_name}] ✗ ERRO INESPERADO ao criar pasta labels: {labels_output_dir} - {e}')
        return False


def process_dataset(
    dataset_path: Path,
    dataset_prefix: str | None = None,
    global_class_mapping: Optional[Dict[str, int]] = None,
    class_mapping: Optional[Dict[str, Dict[str, str]]] = None,
) -> dict:
    """Processa um único dataset.

    Args:
        dataset_path: Caminho para a pasta do dataset (contém data/ e labels.json)
        dataset_prefix: Prefixo para nomes dos arquivos .txt (default: nome da pasta)
        global_class_mapping: Mapeamento global canonical_name -> global_class_id
        class_mapping: Mapeamento dataset -> {original: canonical}

    Returns:
        Dict com resultado da exportação.
    """
    if dataset_prefix is None:
        dataset_prefix = dataset_path.name.lower().replace('-', '').replace('_', '')

    labels_json = dataset_path / 'labels.json'
    data_dir = dataset_path / 'data'
    labels_output_dir = dataset_path / 'labels'
    dataset_name = dataset_path.name

    _log_info(f'[{dataset_name}] Iniciando processamento')
    _log_info(f'[{dataset_name}] JSON de anotações: {labels_json}')
    _log_info(f'[{dataset_name}] Diretório de imagens: {data_dir}')
    _log_info(f'[{dataset_name}] Diretório de saída (labels): {labels_output_dir}')

    # --- PONTO CHAVE 1: Criação/verificação da pasta labels ---
    if not _ensure_labels_dir(labels_output_dir, dataset_name):
        return {
            'images_with_annotations': 0,
            'total_instances_exported': 0,
            'output_dir': str(labels_output_dir),
            'files_created': [],
            'skipped_images': [],
            'missing_image_entries': [],
            'excluded_image_ids': [],
            'excluded_instances': [],
            'error': f'Falha ao criar/acessar pasta labels: {labels_output_dir}'
        }

    # Carrega COCO
    try:
        with open(labels_json, encoding='utf-8') as f:
            coco_data = json.load(f)
        _log_info(f'[{dataset_name}] JSON carregado com sucesso ({len(coco_data.get("annotations", []))} anotações)')
    except Exception as e:
        _log_error(f'[{dataset_name}] Falha ao carregar JSON: {e}')
        return {
            'images_with_annotations': 0,
            'total_instances_exported': 0,
            'output_dir': str(labels_output_dir),
            'files_created': [],
            'skipped_images': [],
            'missing_image_entries': [],
            'excluded_image_ids': [],
            'excluded_instances': [],
            'error': f'Falha ao carregar JSON: {e}'
        }

    # Adiciona images_dir para ajudar a exportação
    coco_data['images_dir'] = str(data_dir)

    # Constrói mapa category_id original -> global_class_id para este dataset
    dataset_category_map = {}
    if global_class_mapping and class_mapping:
        dataset_category_map = build_dataset_category_map(
            coco_data, dataset_name, class_mapping, global_class_mapping
        )
        _log_info(f'[{dataset_name}] Mapeamento de categorias construído: {len(dataset_category_map)} classes')

    # Diretório para visualizações de anotações inválidas
    viz_output_dir = dataset_path / 'viz_invalid'

    # Exporta labels
    _log_info(f'[{dataset_name}] Iniciando exportação de coordenadas (formato YOLO: class_id x y w h)...')
    try:
        result = export_instance_coordinates_by_image(
            coco_data,
            output_dir=labels_output_dir,
            dataset_prefix=dataset_prefix,
            dataset_name=dataset_name,
            global_class_mapping=global_class_mapping,
            dataset_category_map=dataset_category_map,
            viz_output_dir=viz_output_dir,
            viz_enabled=True,
        )
    except Exception as e:
        _log_error(f'[{dataset_name}] Falha na exportação: {e}')
        return {
            'images_with_annotations': 0,
            'total_instances_exported': 0,
            'output_dir': str(labels_output_dir),
            'files_created': [],
            'skipped_images': [],
            'missing_image_entries': [],
            'excluded_image_ids': [],
            'excluded_instances': [],
            'error': f'Falha na exportação: {e}'
        }

    # --- PONTO CHAVE 2: Verificação pós-exportação ---
    files_created = len(result.get('files_created', []))
    instances_exported = result.get('total_instances_exported', 0)

    if files_created > 0:
        _log_info(f'[{dataset_name}] ✓ Exportação concluída: {files_created} arquivos, {instances_exported} instâncias em {labels_output_dir}')
    else:
        _log_warning(f'[{dataset_name}] ⚠ Exportação gerou 0 arquivos! Verifique anotações e imagens.')

    if result.get('missing_image_entries'):
        _log_warning(
            f'[{dataset_name}] ⚠ {len(result["missing_image_entries"])} anotações referenciam '
            f'imagens ausentes no JSON: {result["missing_image_entries"][:10]}'
        )

    if result.get('excluded_instances'):
        _log_warning(
            f'[{dataset_name}] ⚠ {len(result["excluded_instances"])} anotações em '
            f'{len(result["excluded_image_ids"])} imagem(ns) excluída(s) ignoradas: {result["excluded_instances"][:10]}'
        )

    # Log de visualização
    if result.get('viz_enabled'):
        viz_count = result.get('viz_images_saved', 0)
        viz_invalid = result.get('viz_invalid_annotations_count', 0)
        viz_images = result.get('viz_images_with_invalid_count', 0)
        if viz_count > 0:
            _log_info(f'[{dataset_name}] ✓ Visualização: {viz_count} imagens salvas em {viz_output_dir} ({viz_invalid} anotações inválidas em {viz_images} imagens)')
        else:
            _log_warning(f'[{dataset_name}] ⚠ Visualização ativada mas nenhuma imagem salva (OpenCV não disponível?)')

    return result


def main():
    datasets_root = Path(__file__).resolve().parents[2] / 'datasets'

    if not datasets_root.exists():
        _log_error(f'Pasta datasets não encontrada: {datasets_root}')
        return 1

    _log_info(f'Iniciando varredura em: {datasets_root}')

    datasets = find_datasets(datasets_root)

    if not datasets:
        _log_warning('Nenhum dataset válido encontrado.')
        return 0

    _log_info(f'Encontrados {len(datasets)} dataset(s).')

    # Carrega mapeamento de classes
    class_mapping = load_class_mapping()

    # Constrói mapeamento global de classes (único across all datasets)
    _log_info('Construindo mapeamento global de classes...')
    global_class_mapping = build_global_class_mapping(datasets_root, class_mapping)

    if not global_class_mapping:
        _log_warning('Nenhuma classe encontrada nos datasets!')
        return 0

    _log_info(f'Iniciando processamento de {len(datasets)} dataset(s) com {len(global_class_mapping)} classes globais...')

    results = {}
    for dataset_path in datasets:
        try:
            result = process_dataset(
                dataset_path,
                global_class_mapping=global_class_mapping,
                class_mapping=class_mapping,
            )
            results[dataset_path.name] = result
        except Exception as e:
            _log_error(f'Erro não capturado ao processar {dataset_path.name}: {e}')
            results[dataset_path.name] = {'error': str(e)}

    # Resumo final
    _log_info('\n=== RESUMO ===')
    total_files = 0
    total_instances = 0
    for name, result in results.items():
        if 'error' in result:
            _log_info(f'  {name}: ERRO - {result["error"]}')
        else:
            total_files += result.get('images_with_annotations', 0)
            total_instances += result.get('total_instances_exported', 0)
            _log_info(f'  {name}: {result.get("images_with_annotations", 0)} arquivos, {result.get("total_instances_exported", 0)} instâncias')

    _log_info(f'\nTotal: {total_files} arquivos .txt, {total_instances} instâncias')
    _log_info(f'Classes globais (IDs 0-{len(global_class_mapping)-1}): {list(global_class_mapping.keys())}')

    return 0


if __name__ == '__main__':
    sys.exit(main())