# Módulos usados pelo script: csv para planilha, Counter para contagem
import csv
from collections import Counter

# Salva a lista de leads no arquivo leads.csv
def salvar_csv(leads):
    # Abre (ou criar) o arquivo leads.csv para escrita
    with open("leads.csv", "w", newline="", encoding="utf-8") as arquivo:
        # Cria o escritor que transforma dicionários em linhas do csv
        escritor = csv.DictWriter(arquivo, fieldnames=["nome", "telefone", "origem"])
        # Escreve a primeira linha, com os nomes das colunas
        escritor.writeheader()
        # Escreve uma linha para cada lead recebido
        escritor.writerows(leads)

# Lista de leads: cada lead é um dicionário com nome, telefone e origem
leads = [
    {"nome": "Maria Silva", "telefone": "37999990000", "origem": "Instagram"},
    {"nome": "João Pedro", "telefone": "37988880000", "origem": "Google"},
    {"nome": "Ana Costa", "telefone": "37977770000", "origem": "Instagram"},
]
    # Percorre a lista e imprime cada lead em uma linha formatada
for lead in leads:
    print(f"{lead['nome']} - {lead['telefone']} ({lead['origem']})")

    # Filtra só os leads que vieram do Instagram
instagram = [lead for lead in leads if lead["origem"] == "Instagram"]

# Mostra quantos leads do Instagram foram encontrados
print(f"Leads do Instagram: {len(instagram)}")

# Conta quantos leads vieram de cada origem
contagem = Counter(lead["origem"] for lead in leads)

# Imprime o resultado da contagem
print(contagem)

# Chama a função que salva os leads em CSV
salvar_csv(leads)

# Lê o leads.csv e devolve a lista de dicionários
def ler_csv():
    # Abre o leads.csv para leitura
    with open("leads.csv", encoding="utf-8") as arquivo:
        # O DirectReader transforma cada linha do CSV em um dicionário
        leitor = csv.DictReader(arquivo)
        # Converte o leitor em lista e devolve para quem chamou
        return list(leitor)

# Avisa que o arquivo foi salvo
print("Arquivo leads.csv salvo.")

# Chama a função que lê os leads do CSV
leads_lidos = ler_csv()

# Mostra quantos leads foram lidos do arquivo
print(f"Leads lidos do CSV: {len(leads_lidos)}")