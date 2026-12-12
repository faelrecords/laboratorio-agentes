import sys
from pathlib import Path
from collections import Counter

caminho = sys.argv[1] if len(sys.argv) > 1 else "."
pasta = Path(caminho)

arquivos = [a for a in pasta.rglob("*") if a.is_file()]

linhas = []
linhas.append(f"Pasta conferida {pasta}")
linhas.append(f"Total de arquivos {len(arquivos)}")
linhas.append("")

for arquivo in sorted(arquivos):
    tamanho_kb = arquivo.stat().st_size / 1024
    caminho_relativo = arquivo.relative_to(pasta)
    linhas.append(f"- {caminho_relativo} ({tamanho_kb:.1f} KB)")

contagem = Counter(a.suffix for a in arquivos)
linhas.append("")
linhas.append(f"Por extensão: {dict(contagem)}")

relatorio = "\n".join(linhas)
Path("relatorio.txt").write_text(relatorio, encoding="utf-8")

print(relatorio)
print("\nRelatório salvo em relatorio.txt")