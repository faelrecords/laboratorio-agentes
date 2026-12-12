# Ferramentas prontas do Python que vamos usar
import sys                          # lê os argumentos passados no terminal
from pathlib import Path            # lida com pastas e arquivos
from collections import Counter     # conta itens repetidos


# Recebe uma pasta e devolve a lista de todos os arquivos dentro dela,
# descendo em todas as subpastas
def listar_arquivos(pasta):
    return [a for a in pasta.rglob("*") if a.is_file()]

# Recebe a pasta e a lista de arquivo, e devolve o texto do relatório pronto
def montar_relatorio(pasta, arquivos):
    linhas = []
    linhas.append(f"Pasta Conferida: {pasta}")
    linhas.append(f"Total de arquivos: {len(arquivos)}")
    linhas.append("")
    
    for arquivo in sorted(arquivos):
        tamanho_kb = arquivo.stat().st_size / 1024
        caminho_relativo = arquivo.relative_to(pasta)
        linhas.append(f"- {caminho_relativo} ({tamanho_kb:.1f} KB)")

    contagem = Counter(a.suffix for a in arquivos)
    linhas.append("")
    linhas.append(f"Por extensão: {dict(contagem)}")

    return "\n".join(linhas)


# Se você passar uma pasta no terminal, usa ela; senão, usa a pasta atual (".")
caminho = sys.argv[1] if len(sys.argv) > 1 else "."
pasta = Path(caminho)

# Se a pasta não existir, avisa e encerra sem traceback
if not pasta.exists():
    print(f"Erro: a pasta '{caminho}' não existe.")
    sys.exit(1)

# Chama a função para listar os arquivos da pasta escolhida
arquivos = listar_arquivos(pasta)

# Chama a função que monta o texto do relatório
relatorio = montar_relatorio(pasta, arquivos)
Path("relatorio.txt").write_text(relatorio, encoding="utf-8")

# Mostra o relatório no terminal e avisa onde ele foi salvo
print(relatorio)
print("\nRelatório salvo em relatorio.txt")