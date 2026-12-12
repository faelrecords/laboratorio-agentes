# Ferramentas prontas do Python que vamos usar
import sys                          # lê os argumentos passados no terminal
from pathlib import Path            # lida com pastas e arquivos
from collections import Counter     # conta itens repetidos

# Se você passar uma pasta no terminal, usa ela; senão, usa a pasta atual (".")
caminho = sys.argv[1] if len(sys.argv) > 1 else "."
pasta = Path(caminho)

# Lista só os arquivos da pasta, ignorando subpastas
arquivos = [a for a in pasta.iterdir() if a.is_file()]

print(f"Total de arquivos: {len(arquivos)}")

# Para cada arquivo, em ordem alfabética, mostra nome e tamanho em KB
for arquivo in sorted(arquivos):
    tamanho_kb = arquivo.stat().st_size / 1024
    print(f"- {arquivo.name} ({tamanho_kb:.1f} KB)")

# Conta quantos arquivos existem de cada extensão (.py, .md, .png...)
contagem = Counter(a.suffix for a in arquivos)
print(contagem)