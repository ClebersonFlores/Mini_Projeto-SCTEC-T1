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

print("\n--- SPRINT 5: AGRUPAMENTOS DE NEGÓCIO E COMPORTAMENTO VISUAL ---")
sns.set_style("whitegrid")

# Agrupamento 1: Volumetria Transacional por Categoria de Produto
agrup_cat = df.groupby('PR_CAT').size().reset_index(name='Quantidade_Compras')
agrup_cat = agrup_cat.sort_values(by='Quantidade_Compras', ascending=False)
print("\nRanking de Compras por Categoria:")
print(agrup_cat)

# Plotagem 1: Grafico de Barras de Categorias
plt.figure(figsize=(10, 5))
sns.barplot(data=agrup_cat, x='PR_CAT', y='Quantidade_Compras', palette='Blues_r')
plt.title('Giro Operacional: Volume de Compras por Categoria de Produto')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_categorias.png')
plt.close()

# Agrupamento 2: Mapeamento Demográfico por Estado Civil (Mapeamento de Codigos de Origem)
mapa_civil = {'1': 'Casado', '2': 'Divorciado', '3': 'Separado', '4': 'Solteiro', '5': 'Viúvo'}
df['Estado_Civil_Nome'] = df['CL_EC'].map(mapa_civil).fillna('Não Informado')

agrup_civil = df.groupby('Estado_Civil_Nome').size().reset_index(name='Volume_Compras')
print("\nVolume de Compras por Perfil de Estado Civil:")
print(agrup_civil)

# Plotagem 2: Grafico de Barras de Estado Civil
plt.figure(figsize=(8, 4))
sns.barplot(data=agrup_civil, x='Estado_Civil_Nome', y='Volume_Compras', palette='Set2')
plt.title('Comportamento de Compra Segmentado por Estado Civil')
plt.tight_layout()
plt.savefig('grafico_estado_civil.png')
plt.close()

print("Analises consolidadas e graficos gerados com sucesso!")

print("\n--- SPRINT 6: CARGA DOS DADOS (LOAD) ---")
df.to_csv("df_limpo.csv", index=False, sep=';', encoding='utf-8')
print("Base de dados limpa exportada com sucesso em 'df_limpo.csv'. Pipeline encerrado.")