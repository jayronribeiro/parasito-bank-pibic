#!/usr/bin/env python
"""Split datasets into train/test/val (70/15/15) keeping datasets separate with STRATIFIED splitting per class.

Estrutura de saída:
    split/
    ├── train/
    │   ├── parasitoBank/
    │   │   ├── images/      (symlinks para datasets/parasitoBank/data/)
    │   │   └── labels/      (symlinks para datasets/parasitoBank/labels/)
    │   └── Chula-ParasiteEgg-11/
    │       ├── images/
    │       └── labels/
    ├── val/
    │   ├── parasitoBank/
    │   └── Chula-ParasiteEgg-11/
    └── test/
        ├── parasitoBank/
        └── Chula-ParasiteEgg-11/

Stratified splitting:
- Para cada dataset, agrupa imagens por classe dominante (classe com mais instâncias na imagem)
- Divide cada classe proporcionalmente (70/15/15) mantendo a distribuição
- Recombina preservando a proporção global

Filtro de classes comuns (opcional):
- Apenas classes presentes em TODOS os datasets são mantidas
- Imagens sem nenhuma classe comum são descartadas
- Útil para treino multi-dataset com classes alinhadas

Design decisions:
- Mantém datasets SEPARADOS (não mistura) - mais flexível para experimentos
- Usa SYMLINKS - não copia arquivos, economiza espaço e é rápido
- Determinístico - seed fixa para reprodutibilidade
- Extensível - adicionar novo dataset em datasets/ processa automaticamente
"""

import sys
import json
import logging
import random
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Set
from dataclasses import dataclass, field
from collections import defaultdict, Counter

# Adiciona codigo ao path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.dados.normalize_coco import export_instance_coordinates_by_image

# =============================================================================
# CONFIGURAÇÃO DE LOGS
# =============================================================================
LOG_PREFIX = '[DATASET_SPLIT]'
LOG_LEVEL = logging.INFO
LOG_FORMAT = f'%(levelname)s: {LOG_PREFIX} %(message)s'

logging.basicConfig(level=LOG_LEVEL, format=LOG_FORMAT)
logger = logging.getLogger(__name__)

# Seed fixa para reprodutibilidade
SPLIT_SEED = 42
SPLIT_RATIOS = {'train': 0.70, 'val': 0.15, 'test': 0.15}

# Caminho para o arquivo de mapeamento de classes
CLASS_MAPPING_PATH = Path(__file__).resolve().parents[1] / 'config' / 'class_mapping.json'


def load_class_mapping(mapping_path: Path = CLASS_MAPPING_PATH) -> Dict[str, Dict[str, str]]:
    """Carrega o mapeamento de classes do arquivo JSON.

    Returns:
        Dict: {dataset_name: {original_class: canonical_class}}
    """
    if not mapping_path.exists():
        _log_warning(f'Arquivo de mapeamento não encontrado: {mapping_path}. Usando nomes originais.')
        return {}

    try:
        with open(mapping_path, encoding='utf-8') as f:
            data = json.load(f)
        mappings = data.get('mappings', {})
        _log_info(f'Mapeamento de classes carregado para {len(mappings)} dataset(s)')
        for ds_name, ds_mapping in mappings.items():
            _log_info(f'  {ds_name}: {len(ds_mapping)} mapeamento(s)')
        return mappings
    except Exception as e:
        _log_error(f'Erro ao carregar mapeamento de classes: {e}')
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


@dataclass
class DatasetInfo:
    """Informações de um dataset descoberto."""
    name: str
    root_path: Path
    data_dir: Path
    labels_json: Path
    labels_dir: Path  # pasta labels/ gerada por process_all_datasets.py
    # Classes presentes neste dataset (preenchido durante análise)
    classes: Set[str] = field(default_factory=set)


@dataclass
class ImageInfo:
    """Informação de uma imagem com sua classe dominante."""
    image_path: Path
    label_path: Path
    dominant_class: str
    all_classes: List[str]
    annotation_count: int


@dataclass
class SplitResult:
    """Resultado do split para um dataset."""
    dataset_name: str
    train: List[ImageInfo] = field(default_factory=list)
    val: List[ImageInfo] = field(default_factory=list)
    test: List[ImageInfo] = field(default_factory=list)
    # Distribuição por classe
    class_distribution: Dict[str, Dict[str, int]] = field(default_factory=dict)
    # Classes comuns usadas no filtro
    common_classes: Set[str] = field(default_factory=set)
    # Estatísticas de filtro
    filtered_out_count: int = 0


def _log_info(msg: str) -> None:
    logger.info(msg)


def _log_warning(msg: str) -> None:
    logger.warning(msg)


def _log_error(msg: str) -> None:
    logger.error(msg)


def _log_debug(msg: str) -> None:
    logger.debug(msg)


def find_datasets(datasets_root: Path) -> List[DatasetInfo]:
    """Descobre todos os datasets válidos em datasets_root.

    Critério: pasta contendo 'data/' e 'labels.json'.
    Também verifica se 'labels/' existe (gerada por process_all_datasets.py).
    """
    datasets = []

    for item in datasets_root.iterdir():
        if not item.is_dir():
            continue

        data_dir = item / 'data'
        labels_json = item / 'labels.json'
        labels_dir = item / 'labels'

        if not data_dir.is_dir():
            _log_debug(f'Ignorando {item.name}: pasta data/ não encontrada')
            continue
        if not labels_json.is_file():
            _log_debug(f'Ignorando {item.name}: labels.json não encontrado')
            continue
        if not labels_dir.is_dir():
            _log_warning(f'{item.name}: pasta labels/ não encontrada. Rode process_all_datasets.py primeiro.')
            continue

        dataset = DatasetInfo(
            name=item.name,
            root_path=item,
            data_dir=data_dir,
            labels_json=labels_json,
            labels_dir=labels_dir
        )
        datasets.append(dataset)
        _log_info(f'Dataset válido encontrado: {item.name}')

    return datasets


def collect_dataset_classes(dataset: DatasetInfo, class_mapping: Dict[str, Dict[str, str]]) -> Set[str]:
    """Coleta todas as classes presentes em um dataset a partir do COCO JSON (normalizadas)."""
    with open(dataset.labels_json, encoding='utf-8') as f:
        coco_data = json.load(f)

    # Mapeia category_id -> nome da classe (normalizado)
    cat_id_to_name = {}
    for cat in coco_data.get('categories', []):
        original_name = cat['name']
        normalized_name = normalize_class_name(original_name, dataset.name, class_mapping)
        cat_id_to_name[cat['id']] = normalized_name

    # Coleta classes que têm anotações
    classes_with_annotations = set()
    for ann in coco_data.get('annotations', []):
        cat_id = ann.get('category_id')
        if cat_id in cat_id_to_name:
            classes_with_annotations.add(cat_id_to_name[cat_id])

    return classes_with_annotations


def find_common_classes(datasets: List[DatasetInfo], class_mapping: Dict[str, Dict[str, str]]) -> Set[str]:
    """Encontra classes comuns a TODOS os datasets (interseção com normalização).

    Args:
        datasets: Lista de DatasetInfo
        class_mapping: Mapeamento de nomes de classes

    Returns:
        Set com nomes canônicos das classes presentes em todos os datasets
    """
    if not datasets:
        return set()

    # Coleta classes de cada dataset (já normalizadas)
    all_dataset_classes = []
    for dataset in datasets:
        classes = collect_dataset_classes(dataset, class_mapping)
        dataset.classes = classes  # Armazena no objeto
        all_dataset_classes.append(classes)
        _log_info(f'[{dataset.name}] Classes com anotações (normalizadas): {len(classes)} -> {sorted(classes)}')

    # Interseção
    common = set.intersection(*all_dataset_classes) if all_dataset_classes else set()

    _log_info(f'Classes COMUNS a todos os datasets ({len(common)}): {sorted(common)}')

    # Log de classes exclusivas por dataset
    for dataset in datasets:
        exclusive = dataset.classes - common
        if exclusive:
            _log_info(f'[{dataset.name}] Classes EXCLUSIVAS (serão filtradas): {sorted(exclusive)}')

    return common


def filter_images_by_common_classes(
    images: List[ImageInfo],
    common_classes: Set[str],
    dataset_name: str
) -> Tuple[List[ImageInfo], int]:
    """Filtra imagens mantendo apenas as que têm pelo menos uma classe comum.

    Args:
        images: Lista de ImageInfo
        common_classes: Set de classes comuns a todos os datasets
        dataset_name: Nome do dataset (para logs)

    Returns:
        Tuple: (imagens_filtradas, contagem_descartadas)
    """
    if not common_classes:
        _log_warning(f'[{dataset_name}] Nenhuma classe comum definida, mantendo todas as imagens')
        return images, 0

    filtered = []
    discarded = 0

    for img in images:
        # Verifica se a imagem tem pelo menos uma classe comum
        if any(cls in common_classes for cls in img.all_classes):
            filtered.append(img)
        else:
            discarded += 1

    _log_info(f'[{dataset_name}] Imagens após filtro de classes comuns: {len(filtered)} (descartadas: {discarded})')
    return filtered, discarded


def collect_images_with_classes(dataset: DatasetInfo, class_mapping: Dict[str, Dict[str, str]]) -> List[ImageInfo]:
    """Coleta imagens com suas classes a partir do COCO JSON (normalizadas).

    Para cada imagem, determina a classe dominante (a com mais instâncias).
    Retorna lista de ImageInfo com caminho da imagem, label e classe dominante.
    """
    with open(dataset.labels_json, encoding='utf-8') as f:
        coco_data = json.load(f)

    # Mapeia category_id -> nome da classe (normalizado)
    cat_id_to_name = {}
    for cat in coco_data.get('categories', []):
        original_name = cat['name']
        normalized_name = normalize_class_name(original_name, dataset.name, class_mapping)
        cat_id_to_name[cat['id']] = normalized_name

    # Mapeia image_id -> file_name
    id_to_filename = {img['id']: img['file_name'] for img in coco_data.get('images', [])}

    # Agrupa anotações por image_id
    annotations_by_image: Dict[int, List[Dict]] = defaultdict(list)
    for ann in coco_data.get('annotations', []):
        img_id = ann.get('image_id')
        if img_id is not None:
            annotations_by_image[img_id].append(ann)

    dataset_prefix = dataset.name.lower().replace('-', '').replace('_', '')

    images_info = []
    for img_id, anns in annotations_by_image.items():
        filename = id_to_filename.get(img_id)
        if not filename:
            _log_warning(f'[{dataset.name}] Imagem ID {img_id} não tem file_name no JSON')
            continue

        image_path = dataset.data_dir / filename
        label_path = dataset.labels_dir / f"{dataset_prefix}_{Path(filename).stem}.txt"

        if not image_path.exists() or not label_path.exists():
            missing = []
            if not image_path.exists():
                missing.append(f'imagem: {image_path}')
            if not label_path.exists():
                missing.append(f'label: {label_path}')
            _log_warning(f'[{dataset.name}] Par incompleto para {filename}: {", ".join(missing)}')
            continue

        # Conta classes nesta imagem (normalizadas)
        class_counts = Counter()
        for ann in anns:
            cat_id = ann.get('category_id')
            if cat_id in cat_id_to_name:
                class_counts[cat_id_to_name[cat_id]] += 1

        if not class_counts:
            continue

        # Classe dominante = a com mais instâncias
        dominant_class = class_counts.most_common(1)[0][0]
        all_classes = list(class_counts.keys())

        images_info.append(ImageInfo(
            image_path=image_path,
            label_path=label_path,
            dominant_class=dominant_class,
            all_classes=all_classes,
            annotation_count=len(anns)
        ))

    _log_info(f'[{dataset.name}] Imagens com anotações válidas: {len(images_info)}')
    return images_info


def stratified_split(
    images: List[ImageInfo],
    ratios: Dict[str, float],
    seed: int
) -> Dict[str, List[ImageInfo]]:
    """Split estratificado por classe dominante.

    Para cada classe dominante:
    1. Filtra imagens dessa classe
    2. Embaralha com seed determinístico
    3. Divide proporcionalmente
    4. Recombina todas as classes

    Args:
        images: Lista de ImageInfo
        ratios: {'train': 0.7, 'val': 0.15, 'test': 0.15}
        seed: Seed para reprodutibilidade

    Returns:
        Dict com listas para 'train', 'val', 'test'
    """
    if abs(sum(ratios.values()) - 1.0) > 0.001:
        raise ValueError(f'Somas das proporções deve ser 1.0, got {sum(ratios.values())}')

    # Agrupa por classe dominante
    by_class: Dict[str, List[ImageInfo]] = defaultdict(list)
    for img in images:
        by_class[img.dominant_class].append(img)

    _log_info(f'Classes dominantes encontradas: {len(by_class)}')
    for cls, imgs in sorted(by_class.items()):
        _log_info(f'  {cls}: {len(imgs)} imagens')

    rng = random.Random(seed)
    splits = {'train': [], 'val': [], 'test': []}

    # Para cada classe, faz split proporcional
    for cls, cls_images in by_class.items():
        rng.shuffle(cls_images)
        n_total = len(cls_images)
        n_train = int(n_total * ratios['train'])
        n_val = int(n_total * ratios['val'])

        splits['train'].extend(cls_images[:n_train])
        splits['val'].extend(cls_images[n_train:n_train + n_val])
        splits['test'].extend(cls_images[n_train + n_val:])

    # Embaralha cada split final para misturar classes
    for split_name in splits:
        rng.shuffle(splits[split_name])

    return splits


def compute_class_distribution(images: List[ImageInfo]) -> Dict[str, int]:
    """Computa distribuição de classes dominantes."""
    return dict(Counter(img.dominant_class for img in images))


def create_split_dirs(split_root: Path, dataset_name: str) -> Dict[str, Dict[str, Path]]:
    """Cria estrutura de diretórios para o split de um dataset."""
    paths = {}
    for split_name in ['train', 'val', 'test']:
        split_dataset_dir = split_root / split_name / dataset_name
        images_dir = split_dataset_dir / 'images'
        labels_dir = split_dataset_dir / 'labels'
        images_dir.mkdir(parents=True, exist_ok=True)
        labels_dir.mkdir(parents=True, exist_ok=True)
        paths[split_name] = {'images': images_dir, 'labels': labels_dir}
    return paths


def create_symlinks(images: List[ImageInfo], target_dirs: Dict[str, Path], dataset_name: str) -> int:
    """Cria symlinks para os pares de (imagem, label) nos diretórios alvo."""
    created = 0
    for img_info in images:
        try:
            img_link = target_dirs['images'] / img_info.image_path.name
            lbl_link = target_dirs['labels'] / img_info.label_path.name

            if not img_link.exists():
                img_link.symlink_to(img_info.image_path.resolve())
            if not lbl_link.exists():
                lbl_link.symlink_to(img_info.label_path.resolve())
            created += 1
        except Exception as e:
            _log_warning(f'[{dataset_name}] Falha ao criar symlink para {img_info.image_path.name}: {e}')

    return created


def generate_manifest(split_root: Path, results: List[SplitResult], ratios: Dict[str, float], seed: int) -> None:
    """Gera arquivo manifest.json com metadados do split incluindo distribuição por classe."""
    manifest = {
        'split_ratios': ratios,
        'seed': seed,
        'stratified': True,
        'datasets': {}
    }

    for result in results:
        # Distribuição geral
        dist = compute_class_distribution(result.train + result.val + result.test)
        train_dist = compute_class_distribution(result.train)
        val_dist = compute_class_distribution(result.val)
        test_dist = compute_class_distribution(result.test)

        manifest['datasets'][result.dataset_name] = {
            'train': len(result.train),
            'val': len(result.val),
            'test': len(result.test),
            'total': len(result.train) + len(result.val) + len(result.test),
            'class_distribution_total': dist,
            'class_distribution_train': train_dist,
            'class_distribution_val': val_dist,
            'class_distribution_test': test_dist,
        }

    manifest_path = split_root / 'manifest.json'
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    _log_info(f'Manifest salvo em: {manifest_path}')


def process_split(
    datasets_root: Path,
    split_root: Path,
    ratios: Optional[Dict[str, float]] = None,
    seed: Optional[int] = None,
    filter_common_classes: bool = False
) -> List[SplitResult]:
    """Função principal do split estratificado.

    Args:
        datasets_root: Pasta raiz com datasets
        split_root: Pasta onde criar split/
        ratios: Proporções train/val/test
        seed: Seed para reprodutibilidade
        filter_common_classes: Se True, mantém apenas classes comuns a todos os datasets
    """
    ratios = ratios or SPLIT_RATIOS
    seed = seed or SPLIT_SEED

    _log_info(f'Iniciando split ESTRATIFICADO {ratios} (seed={seed})')
    _log_info(f'Datasets root: {datasets_root}')
    _log_info(f'Split root: {split_root}')
    if filter_common_classes:
        _log_info('Filtro de classes comuns: ATIVADO')

    # 1. Descobre datasets
    datasets = find_datasets(datasets_root)
    if not datasets:
        _log_error('Nenhum dataset válido encontrado!')
        return []

    # Carrega mapeamento de classes (para normalização)
    class_mapping = load_class_mapping()

    # 2. Se filtro ativo, encontra classes comuns ANTES de processar cada dataset
    common_classes = set()
    if filter_common_classes:
        common_classes = find_common_classes(datasets, class_mapping)
        if not common_classes:
            _log_warning('Nenhuma classe comum encontrada entre os datasets! O filtro não terá efeito.')

    # 3. Processa cada dataset
    all_results = []

    for dataset in datasets:
        _log_info(f'--- Processando {dataset.name} (estratificado) ---')

        # Coleta imagens com classes (normalizadas)
        images = collect_images_with_classes(dataset, class_mapping)
        if not images:
            _log_warning(f'[{dataset.name}] Nenhuma imagem válida encontrada, pulando')
            continue

        # Filtro de classes comuns (se ativo)
        filtered_out = 0
        if filter_common_classes and common_classes:
            images, filtered_out = filter_images_by_common_classes(images, common_classes, dataset.name)
            if not images:
                _log_warning(f'[{dataset.name}] Todas as imagens filtradas! Pulando dataset.')
                continue

        # Split estratificado
        splits = stratified_split(images, ratios, seed)

        # Cria estrutura de diretórios
        split_dirs = create_split_dirs(split_root, dataset.name)

        # Cria symlinks
        for split_name in ['train', 'val', 'test']:
            count = create_symlinks(splits[split_name], split_dirs[split_name], dataset.name)
            _log_info(f'[{dataset.name}] {split_name}: {count} pares linkados')

        result = SplitResult(
            dataset_name=dataset.name,
            train=splits['train'],
            val=splits['val'],
            test=splits['test'],
            common_classes=common_classes if filter_common_classes else set(),
            filtered_out_count=filtered_out
        )
        all_results.append(result)

    # 4. Gera manifest
    generate_manifest(split_root, all_results, ratios, seed)

    # Resumo
    _log_info('\n=== RESUMO DO SPLIT ESTRATIFICADO ===')
    for result in all_results:
        total = len(result.train) + len(result.val) + len(result.test)
        _log_info(f'  {result.dataset_name}: train={len(result.train)}, val={len(result.val)}, test={len(result.test)} (total={total}, filtradas={result.filtered_out_count})')
        if result.common_classes:
            _log_info(f'    Classes comuns usadas: {sorted(result.common_classes)}')
        # Mostra distribuição por classe
        train_dist = compute_class_distribution(result.train)
        val_dist = compute_class_distribution(result.val)
        test_dist = compute_class_distribution(result.test)
        all_classes = set(train_dist) | set(val_dist) | set(test_dist)
        for cls in sorted(all_classes):
            t = train_dist.get(cls, 0)
            v = val_dist.get(cls, 0)
            te = test_dist.get(cls, 0)
            _log_info(f'    {cls}: train={t}, val={v}, test={te} (total={t+v+te})')

    return all_results


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Split datasets into train/val/test with STRATIFIED sampling per class')
    parser.add_argument(
        '--datasets-root',
        type=Path,
        default=Path(__file__).resolve().parents[2] / 'datasets',
        help='Pasta raiz dos datasets (default: projeto/datasets)'
    )
    parser.add_argument(
        '--split-root',
        type=Path,
        default=Path(__file__).resolve().parents[2] / 'split',
        help='Pasta onde criar split/ (default: projeto/split)'
    )
    parser.add_argument(
        '--train-ratio',
        type=float,
        default=0.70,
        help='Proporção treino (default: 0.70)'
    )
    parser.add_argument(
        '--val-ratio',
        type=float,
        default=0.15,
        help='Proporção validação (default: 0.15)'
    )
    parser.add_argument(
        '--test-ratio',
        type=float,
        default=0.15,
        help='Proporção teste (default: 0.15)'
    )
    parser.add_argument(
        '--seed',
        type=int,
        default=42,
        help='Seed para reprodutibilidade (default: 42)'
    )
    parser.add_argument(
        '--copy',
        action='store_true',
        help='Copiar arquivos em vez de symlink (default: symlink)'
    )
    parser.add_argument(
        '--no-stratify',
        action='store_true',
        help='Desabilita split estratificado (usa split aleatório simples)'
    )
    parser.add_argument(
        '--filter-common-classes',
        action='store_true',
        help='Mantém apenas classes presentes em TODOS os datasets (interseção)'
    )

    args = parser.parse_args()

    ratios = {'train': args.train_ratio, 'val': args.val_ratio, 'test': args.test_ratio}

    if abs(sum(ratios.values()) - 1.0) > 0.001:
        _log_error(f'Proporções devem somar 1.0, got {sum(ratios.values())}')
        return 1

    results = process_split(
        datasets_root=args.datasets_root,
        split_root=args.split_root,
        ratios=ratios,
        seed=args.seed,
        filter_common_classes=args.filter_common_classes
    )

    if not results:
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())