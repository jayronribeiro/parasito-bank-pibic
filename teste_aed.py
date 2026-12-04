
import pandas as pd
import numpy as np
import matplotlib.pyplot as mtp
import json as js



imagens = {
        'numero de imagens baixa qualidade': 'número',
        'lista imagens baixa qualidade': ['id', 'id', 'id'],

        'número de imagen corrompidas': 'número',
        'lista de imagens corrompidas': ['id', 'id', 'id'],

        'número de imagens pós limpeza': 'número',
        'formatos de arquivos encontrados': ['formato 1', 'formato2', '...'],
        'dimensões encontradas': ['formato1', 'formato2', '...']
}

arq = '/home/jwksjsjs/parasito-bank/username-password-recovery-code.csv'

csv = pd.read_csv(arq)
img = pd.DataFrame(imagens)

img.shape

print(csv)
csv.head()
csv.shape