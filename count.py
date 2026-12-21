#!/usr/bin/env python3
"""Verify image/label pairs in YOLO split directories."""

import os
from pathlib import Path


def verify_split(split_root: str, datasets: list, splits: list = None) -> dict:
    """
    Verify that each image has a corresponding label and vice versa.

    Args:
        split_root: Root path of split directory (e.g., '/home/.../split')
        datasets: List of dataset names (e.g., ['Chula-ParasiteEgg-11', 'parasitoBank'])
        splits: List of split names (default: ['train', 'val', 'test'])

    Returns:
        Dict with verification results
    """
    if splits is None:
        splits = ['train', 'val', 'test']

    results = {}
    total_images = 0
    total_labels = 0
    total_matched = 0

    for split_name in splits:
        for dataset_name in datasets:
            img_dir = Path(split_root) / split_name / dataset_name / 'images'
            lbl_dir = Path(split_root) / split_name / dataset_name / 'labels'

            if not img_dir.exists() or not lbl_dir.exists():
                print(f'⚠ MISSING DIR: {img_dir} or {lbl_dir}')
                continue

            # Get base names (without extension)
            images = {f.stem for f in img_dir.iterdir() if f.suffix.lower() in ('.jpg', '.jpeg', '.png')}
            labels = {f.stem for f in lbl_dir.iterdir() if f.suffix.lower() == '.txt'}

            matched = images & labels
            only_img = images - labels
            only_lbl = labels - images

            key = f'{split_name}/{dataset_name}'
            results[key] = {
                'images': len(images),
                'labels': len(labels),
                'matched': len(matched),
                'missing_labels': sorted(only_img),
                'missing_images': sorted(only_lbl),
            }

            total_images += len(images)
            total_labels += len(labels)
            total_matched += len(matched)

            status = '✓' if len(only_img) == 0 and len(only_lbl) == 0 else '✗'
            print(f'{status} {key}: images={len(images)}, labels={len(labels)}, matched={len(matched)}')

            if only_img:
                print(f'  → {len(only_img)} images missing labels: {list(only_img)[:5]}...')
            if only_lbl:
                print(f'  → {len(only_lbl)} labels missing images: {list(only_lbl)[:5]}...')

    # Summary
    print(f'\n=== SUMMARY ===')
    print(f'Total images: {total_images}')
    print(f'Total labels: {total_labels}')
    print(f'Total matched pairs: {total_matched}')
    print(f'Mismatched: {total_images + total_labels - 2 * total_matched}')

    if total_images == total_labels == total_matched:
        print('✓ ALL PAIRS MATCH PERFECTLY')
    else:
        print('✗ MISMATCH DETECTED')

    return results


if __name__ == '__main__':
    SPLIT_ROOT = '/home/jwksjsjs/parasito-bank/split'
    DATASETS = ['Chula-ParasiteEgg-11', 'parasitoBank']

    verify_split(SPLIT_ROOT, DATASETS)