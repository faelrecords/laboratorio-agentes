# Módulos usados pelo script: csv para planilha, Counter para contagem
# unicodedata separa letras dos acentos, para podermos removê-los
import csv
from collections import Counter
import unicodedata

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

# Lê o leads.csv e devolve a lista de dicionários
def ler_csv():
    # Abre o leads.csv para leitura
    with open("leads.csv", encoding="utf-8") as arquivo:
        # O DirectReader transforma cada linha do CSV em um dicionário
        leitor = csv.DictReader(arquivo)
        # Converte o leitor em lista e devolve para quem chamou
        return list(leitor)

# Limpa um texto: tira espaços das pontas e padroniza a caixa
def limpar_texto(texto):
    # strip() remove espaços do começo e do fim
    # lower() coloca tudo em minúsculas
    return texto.strip().lower()

# Limpa um telefone: mantém só os dígitos e remove o código do país
def limpar_telefone(telefone):
    # Junta apenas os caracteres que são dígitos, descartando o resto
    digitos = "".join(caractere for caractere in telefone if caractere.isdigit())
    # Se começar com 55 e tiver tamanho de número com código do país, corta o 55
    if digitos.startswith("55") and len(digitos) > 11:
        digitos = digitos[2:]
    # Devolve o telefone padronizado, só com DDD e número
    return digitos

# Limpa um nome: apara pontas, junta espaços repetidos e padroniza a caixa
def limpar_nome(nome):
    # split() quebra o nome em palavras, descartando espaços repetidos
    # join() remonta com um único espaço entre cada palavra
    nome = " ".join(nome.split())
    # title() coloca a primeira letra de cada palavra em maiúscula
    return nome.title()

# Recebe um lead sujo e devolve um lead novo, com todos os campos limpos
def limpar_lead(lead):
    # Monta um dicionário novo, campo a campo, usando as limpezas
    return {
        "nome": limpar_nome(lead["nome"]),
        "telefone": limpar_telefone(lead["telefone"]),
        "origem": limpar_texto(lead["origem"]),
    }  

# Transforma um nome em nome de arquivo seguro: sem acento, sem espaço, sem símbolo
def nome_arquivo(nome):
    # Separa cada letra do seu acento: "ã" vira "a" + acento solto
    decomposto = unicodedata.normalize("NFKD", nome)
    # Mantém só os caracteres que não são acento solto
    sem_acento = "".join(c for c in decomposto if not unicodedata.combining(c))
    # Baixa a caixa e troca qualquer sequência de não-letra/número por hífen
    seguro = "".join(c if c.isalnum() else "-" for c in sem_acento.lower())
    # Junta hífens repetidos e apara hífen das pontas
    return "-".join(parte for parte in seguro.split("-") if parte)

# Lista de leads como chegam do mundo real: com sujeira
leads = [
    {"nome": "  Maria Silva  ", "telefone": "(37) 99999-0000", "origem": "instagram"},
    {"nome": "João  Pedro", "telefone": "37 98888-0000", "origem": "Google "},
    {"nome": "ANA COSTA", "telefone": "+55 37 97777-0000", "origem": "INSTAGRAM"},
]

# Limpa todos os leads de uma vez; daqui para baixo, só dado limpo
leads = [limpar_lead(lead) for lead in leads]

# Percorre a lista e imprime cada lead em uma linha formatada
for lead in leads:
    # Imprime o lead com nome e telefone já limpos
    # Imprime cada lead, que já chega limpo da lista
    print(f"{lead['nome']} - {lead['telefone']} ({lead['origem']})")

# Filtra só os leads do Instagram
instagram = [lead for lead in leads if lead["origem"] == "instagram"]

# Mostra quantos leads do Instagram foram encontrados
print(f"Leads do Instagram: {len(instagram)}")

# Conta quantos leads vieram de cada origem
contagem = Counter(lead["origem"] for lead in leads)

# Imprime o resultado da contagem
print(contagem)

# Chama a função que salva os leads em CSV
salvar_csv(leads)

# Avisa que o arquivo foi salvo
print("Arquivo leads.csv salvo.")

# Chama a função que lê os leads do CSV
leads_lidos = ler_csv()

# Mostra quantos leads foram lidos do arquivo
print(f"Leads lidos do CSV: {len(leads_lidos)}")

# Testa o nome de arquivo seguro para cada lead
for lead in leads:
    print(f"{lead['nome']} -> {nome_arquivo(lead['nome'])}.mp3")