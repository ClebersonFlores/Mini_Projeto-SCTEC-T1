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

print("\n--- SPRINT 2 & 3: TRATAMENTO DE INCONSISTÊNCIAS E REGRAS DE NEGÓCIO ---")

# Tratando strings de erro do sistema de origem mascaradas como texto
df.replace("#N/D", np.nan, inplace=True)

# Criterio 4: Tratamento condicional de nulos na dimensao Categoria
df['PR_CAT'] = df['PR_CAT'].fillna("Sem Categoria").str.strip()

# Remocao de linhas com dados de identificacao criticos ausentes
df.dropna(subset=['PR_NOME', 'CL_GENERO'], inplace=True)

# Criterio 5: Eliminacao de duplicatas para garantir a unicidade das transacoes
df.drop_duplicates(inplace=True)

# Criterio 5: Conversao e padronizacao cronologica da coluna de tempo
df['DATA'] = pd.to_datetime(df['DATA'], format='%d/%m/%Y', errors='coerce')

print("Pipeline de qualidade de dados (Limpeza e Padronizacao) concluido!")

print("\n--- SPRINT 4: PROCESSAMENTO E ESTATÍSTICA DESCRITIVA ---")

# Tipagem correta da variavel discreta de contagem de filhos
df['CL_FHL'] = pd.to_numeric(df['CL_FHL'], errors='coerce').fillna(0).astype(int)

print("Métricas Estatísticas da Distribuição Familiar (CL_FHL):")
print(f" - Média Aritmética: {df['CL_FHL'].mean():.2f}")
print(f" - Mediana (Percentil 50): {df['CL_FHL'].median()}")
print(f" - Desvio Padrão (Dispersão): {df['CL_FHL'].std():.2f}")
print(f" - Limite Mínimo Encontrado: {df['CL_FHL'].min()}")
print(f" - Limite Máximo Encontrado: {df['CL_FHL'].max()}")