"""Gabungan seluruh adegan episode ini. Pecah per bagian: adegan1.py, adegan2.py, ... supaya satu bagian bisa dibaca dan diubah sendiri."""
import os
from alat5 import *
for _m in ('adegan1', 'adegan2', 'adegan3', 'adegan4', 'adegan5'):
    try: exec(f'from {_m} import *')
    except ModuleNotFoundError as e:
        if e.name != _m: raise
