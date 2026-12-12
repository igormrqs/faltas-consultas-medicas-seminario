"""Executa as células Python da referência sem depender do kernel Jupyter.

Uso: python scripts/validar_treino.py (a partir da raiz do projeto).
O teste final deve permanecer bloqueado durante esta verificação.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')

notebook = json.loads(Path('faltas_consultas.ipynb').read_text(encoding='utf-8'))
namespace = {}
for i, cell in enumerate(notebook['cells']):
    if cell['cell_type'] != 'code':
        continue
    source = ''.join(cell['source'])
    # Não executar a célula que contém a avaliação final, independentemente da flag.
    if 'LIBERAR_TESTE_FINAL' in source:
        print('Avaliação final ignorada pelo verificador de treino.')
        continue
    print(f'\nCélula {i}:', flush=True)
    exec(compile(source, f'cell_{i}', 'exec'), namespace)
print('\nTreino executado com sucesso.')
