"""Fixa as sementes aleatórias e grava as versões das bibliotecas e do ambiente a cada execução (1.1, 6.3)."""
print(1)
coco = {

    'images': 1,
    'asj': 2,
    'esj': 3

}
if not('images' or 'annotations' or 'categories') in coco.keys():
    print(0)

print(coco.keys())