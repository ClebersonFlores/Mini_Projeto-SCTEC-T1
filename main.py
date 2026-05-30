import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("--- SPRINT 1: EXTRAÇÃO E HIGIENIZAÇÃO DE METADADOS ---")

# Leitura estruturada nativa via DictReader (Exigencia do Criterio 3)
dados_nativos = []
with open("Varejo.csv", mode='r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=';') 
    for linha in leitor:
        dados_nativos.append(linha)

# Convertendo a estrutura nativa para objeto DataFrame do Pandas
df = pd.DataFrame(dados_nativos)

# Expurgando espaços em branco invisiveis nos nomes das colunas
df.columns = df.columns.str.strip()

# Removendo colunas fantasmas geradas por delimitadores sobressalentes
colunas_invalidas = [c for c in df.columns if 'Unnamed' in c or c == '']
if colunas_invalidas:
    df.drop(columns=colunas_invalidas, inplace=True)

print(f"Sucesso! {len(df)} registros carregados e estruturados.")