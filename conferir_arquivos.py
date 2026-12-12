from pathlib import Path
from collections import Counter

pasta = Path(".")
arquivos = [a for a in pasta.iterdir() if a.is_file()]
print(f"Total de arquivos: {len(arquivos)}")

for arquivo in arquivos:
    print("-", arquivo.name)

contagem = Counter(a.suffix for a in arquivos)
print(contagem)