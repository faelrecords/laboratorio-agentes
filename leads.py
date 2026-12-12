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

# Importa o Counter, que conta quantas vezes cada item aparece
from collections import Counter

# Conta quantos leads vieram de cada origem
contagem = Counter(lead["origem"] for lead in leads)

# Imprime o resultado da contagem
print(contagem)

# Importa o módulo csv, que escreve arquivos no formato de planilha
import csv

# Abre (ou cria) o arquivo leads.csv para escrita
with open("leads.csv", "w", newline="", encoding="utf-8") as arquivo:
    # Cria o escritor que sabe transformar dicionários em linhas do CSV
    escritor = csv.DictWriter(arquivo, fieldnames=["nome", "telefone", "origem"])
    # Escreve a primeira linha, com os nomes das colunas
    escritor.writeheader()
    # Escreve uma linha para cada lead da lista
    escritor.writerows(leads)

# Avisa que o arquivo foi salvo
print("Arquivo leads.csv salvo.")