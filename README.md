# Parasito Bank - Pipeline de Dados Parasitários

Pipeline completo para processamento de datasets de imagens parasitárias: **COCO → YOLO → Split Estratificado** com normalização cross-dataset de classes.

---

## 📋 Visão Geral

Este projeto processa múltiplos datasets de ovos de parasitas no formato COCO, exporta labels no formato YOLO com **IDs de classes globais únicos**, e realiza split estratificado (70/15/15) mantendo datasets separados via symlinks.

### Datasets Suportados
| Dataset | Classes | Imagens | Instâncias |
|---------|---------|---------|------------|
| `parasitoBank` | 13 | 779 | 1.620 |
| `Chula-ParasiteEgg-11` | 11 | 11.000 | 11.031 |
| **Total** | **21 únicas** | **11.779** | **12.651** |

### Classes Globais (IDs 0-20)
```yaml
0: Ascaris lumbricoides        # Comum aos 2 datasets
1: Capillaria philippinensis
2: Enterobius vermicularis
3: Fasciolopsis buski
4: Hookworm egg
5: Hymenolepis diminuta
6: Hymenolepis nana
7: Opisthorchis viverrine
8: Paragonimus spp
9: Taenia spp. egg             # Comum aos 2 datasets
10: Trichuris trichiura        # Comum aos 2 datasets
11: blastocystis
12: chillomastix
13: coccidia
14: complejoEntamoeba
15: endolimaxNana
16: entamoebaColi
17: entamoebaHart
18: giardia
19: iodamoeba
20: strongyloides
```

---

## 🚀 Quick Start

### 1. Estrutura Esperada
```
parasito-bank/
├── datasets/
│   ├── parasitoBank/
│   │   ├── data/           # Imagens (.jpg)
│   │   └── labels.json     # Anotações COCO
│   └── Chula-ParasiteEgg-11/
│       ├── data/
│       └── labels.json
├── codigo/
│   ├── scripts/
│   │   ├── process_all_datasets.py
│   │   └── split_datasets.py
│   └── src/dados/
│       └── normalize_coco.py
├── codigo/config/
│   ├── class_mapping.json   # Normalização cross-dataset
│   └── trein.yaml           # Config YOLO (nc=21, names=...)
└── requirements.txt
```

### 2. Instalação
```bash
pip install -r requirements.txt
# Apenas: pillow>=10.0.0
# Para treino YOLO (opcional): pip install ultralytics torch torchvision
```

### 3. Pipeline Completo (3 comandos)

```bash
# 1. Exporta labels YOLO (class_id x y w h) para cada dataset
python3 codigo/scripts/process_all_datasets.py

# 2. Split estratificado 70/15/15 (symlinks, datasets separados)
python3 codigo/scripts/split_datasets.py

# 3. (Opcional) Diagnóstico completo de um dataset
python3 -m codigo.src.dados.main_analise datasets/parasitoBank/labels.json
```

---

## 📁 Saídas Geradas

### Labels YOLO (`datasets/*/labels/`)
```
parasitobank_parasiteField100.txt
chulaparasiteegg11_Ascaris lumbricoides_0001.txt
```
**Formato:** `class_id x_center y_center width height` (pixels absolutos)

### Split Estratificado (`split/`)
```
split/
├── train/
│   ├── parasitoBank/{images,labels}/
│   └── Chula-ParasiteEgg-11/{images,labels}/
├── val/
├── test/
└── manifest.json   # Metadados + distribuição por classe
```

### Visualização de Anotações Inválidas (`datasets/*/viz_invalid/`)
Geração automática de imagens anotadas para debug de bounding boxes fora dos limites:

```
datasets/Chula-ParasiteEgg-11/viz_invalid/
├── chulaparasiteegg11_Ascaris lumbricoides_0099_invalid.jpg
├── chulaparasiteegg11_Hookworm egg_0339_invalid.jpg
└── ...
```

**Funcionalidades:**
- **Ativação automática** via `viz_enabled=True` em `export_instance_coordinates_by_image()`
- **Uma imagem por `image_id`** com anotações inválidas (sem duplicação)
- **Todas as instâncias desenhadas** (válidas + inválidas) na mesma imagem
- **Cores por tipo de erro:**
  - 🟢 Verde = válida
  - 🔴 Vermelho = fora dos limites (`x+w > W` ou `y+h > H`)
  - 🔵 Azul = coordenada negativa (`x < 0` ou `y < 0`)
  - 🟡 Amarelo = outros erros
- **Labels informativos** com `ID:xxx TIPO Classe`
- **Salvo em** `datasets/<dataset>/viz_invalid/`

**Estatísticas no retorno da exportação:**
```python
{
    'viz_enabled': True,
    'viz_invalid_annotations_count': 99,
    'viz_images_with_invalid_count': 99,
    'viz_images_saved': 99,
    'viz_output_dir': 'datasets/Chula-ParasiteEgg-11/viz_invalid'
}
```

---

## ⚙️ Configuração

### `class_mapping.json` - Normalização Cross-Dataset
Mapeia nomes originais → canônicos para unificar classes entre datasets:
```json
{
  "mappings": {
    "parasitoBank": {
      "tricocefalo": "Trichuris trichiura",
      "taenia": "Taenia spp. egg",
      "ascarisLumbricoides": "Ascaris lumbricoides"
    },
    "Chula-ParasiteEgg-11": {
      "Trichuris trichiura": "Trichuris trichiura",
      "Taenia spp. egg": "Taenia spp. egg",
      "Ascaris lumbricoides": "Ascaris lumbricoides"
    }
  }
}
```

### `trein.yaml` - Config YOLO
```yaml
path  : /content/drive/MyDrive/split
trein : train
test  : test
val   : val
nc    : 21
names : [Ascaris lumbricoides, Capillaria philippinensis, ...]
```

---

## 🔧 Scripts Principais

| Script | Função |
|--------|--------|
| `process_all_datasets.py` | Auto-descoberta datasets → exporta labels YOLO com IDs globais |
| `split_datasets.py` | Split estratificado por classe dominante (70/15/15) |
| `main_analise.py` | Diagnóstico completo + exportação labels (single dataset) |
| `normalize_coco.py` | Core: COCO → estrutura normalizada + export YOLO |

### Opções `split_datasets.py`
```bash
# Split padrão (70/15/15, seed=42)
python3 codigo/scripts/split_datasets.py

# Custom ratios
python3 codigo/scripts/split_datasets.py --train-ratio 0.8 --val-ratio 0.1 --test-ratio 0.1

# Filtrar apenas classes comuns a TODOS os datasets
python3 codigo/scripts/split_datasets.py --filter-common-classes

# Copiar arquivos ao invés de symlinks
python3 codigo/scripts/split_datasets.py --copy
```

---

## 📊 Manifest do Split
`split/manifest.json` contém distribuição por classe por split:
```json
{
  "split_ratios": {"train": 0.7, "val": 0.15, "test": 0.15},
  "seed": 42,
  "stratified": true,
  "datasets": {
    "parasitoBank": {
      "train": 539, "val": 110, "test": 129,
      "class_distribution_train": {"Ascaris lumbricoides": 31, ...}
    },
    "Chula-ParasiteEgg-11": {
      "train": 7700, "val": 1650, "test": 1650,
      "class_distribution_train": {"Ascaris lumbricoides": 700, ...}
    }
  }
}
```

---

## 🎯 Design Decisions

1. **IDs Globais Únicos** - Classes mapeadas via `class_mapping.json` recebem IDs 0-20 consistentes across datasets
2. **Formato YOLO Nativo** - `class_id x y w h` (pixels absolutos, conversão para normalizado no treino)
3. **Symlinks no Split** - Zero duplicação de dados, split instantâneo
4. **Datasets Separados** - Não mistura `parasitoBank` com `Chula`; flexível para experimentos multi-domínio
5. **Stratified by Dominant Class** - Cada imagem atribuída à classe com mais instâncias; split proporcional por classe
6. **Determinístico** - Seed fixa (42), ordenação alfabética para reprodutibilidade
7. **Auto-descoberta** - Novo dataset em `datasets/` é processado automaticamente

---

## 📝 Licença

Projeto acadêmico - Parasito Bank Dataset Pipeline.

---

## 🤝 Contribuição

1. Adicione dataset em `datasets/<nome>/` com `data/` e `labels.json`
2. Atualize `class_mapping.json` se houver novas classes
3. Rode `process_all_datasets.py` → `split_datasets.py`
4. Verifique `split/manifest.json`

---

*Gerado com base no pipeline implementado em Dez/2026*