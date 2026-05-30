# 📊 Pipeline de Analise de Dados com Python: SCTEC
> **Status do Projeto:** Concluído 🚀

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Git](https://img.shields.io/badge/Git-Control--Versão-F05032?style=for-the-badge&logo=git&logoColor=white)
![SCTEC](https://img.shields.io/badge/SENAI-SCTEC--T1-red?style=for-the-badge)

**Estudante:** Cleberson Flores  
**Curso:** Análise de Dados com Python  
**Turma:** Turma 1 - SCTEC  
**Dataset de Origem:** Transações de Varejo (830.000 registros / Base Kaggle)

---

## 🚀 Como Rodar o Programa Completo (Passo a Passo Simples)

Se você quer ver a mágica acontecer no seu computador, é só seguir este caminho como se fosse um jogo de pecinhas:

1. **Baixe o código para o seu computador:** Abra o seu terminal e use o comando do Git para puxar a pasta do projeto:
   ```bash
   git clone [https://github.com/ClebersonFlores/Mini_Projeto-SCTEC-T1.git](https://github.com/ClebersonFlores/Mini_Projeto-SCTEC-T1.git)
2. **Entre na pasta do projeto:** 
    ```bash
   cd Mini_Projeto-SCTEC-T1
3.  **Ligue o "ambiente protegido" (Virtual Environment):** Para que as pecinhas deste projeto não se misturem com as outras coisas do seu computador, ative o ambiente virtual isolado:
    ```bash
    python -m venv .venv
    .venv\Scripts\activate
4.  **Baixe as ferramentas necessárias (A lista de compras):** Com um único comando, o Python vai ler o arquivo requirements.txt e instalar todas as bibliotecas necessárias automaticamente dentro da sua bolha protegida:
    ```bash
    pip install -r requirements.txt
5. **Execute o script principal:** Agora é só dar o comando de partida para o pipeline rodar o código inteiro:
    ```bash
    python main.py

## 📌 1. Visão Geral do Projeto e Desafio de Negócio
Este repositório contém o desenvolvimento de um pipeline robusto de ETL (Extract, Transform, Load) e Análise Exploratória de Dados (AED) focado em Data Quality e governança.

O grande desafio deste projeto não foi apenas manipular um volume considerável de dados (mais de 800 mil linhas), mas sim identificar e mitigar anomalias ocultas geradas pelo sistema de origem (como delimitações órfãs e dados sintéticos mascarados) que corromperiam qualquer análise estatística posterior se fossem negligenciadas.

### 🎯 Objetivos Estratégicos:
Garantir a Idoneidade dos Dados: Limpeza profunda de nulos textuais e registros redundantes.

Isolamento de Ambiente: Utilização de ecossistema virtual para reprodutibilidade e portabilidade em produção.

Geração de Inteligência Comercial: Extração de padrões comportamentais e métricas de distribuição familiar do público-alvo para direcionamento de campanhas.

## 2. Arquitetura do Repositório
O projeto segue rigorosamente o padrão de organização de projetos de dados de mercado, desacoplando o ambiente de execução local dos artefatos de código e documentação.

Mini_Projeto-SCTEC-T1/
│
├── .venv/                      # Ambiente virtual isolado (Ignorado no controle de versão)
├── .gitignore                  # Regras de exclusão de arquivos locais/temporários
├── requirements.txt            # Manifesto de dependências e versões do ecossistema
├── README.md                   # Documentação técnica e relatório executivo
├── main.py                     # Script principal do pipeline de ETL e Análise
├── df_limpo.csv                # Output final: Dataset higienizado (Delimitador ';')
├── grafico_categorias.png      # Artefato Visual 1: Giro Operacional
└── grafico_estado_civil.png    # Artefato Visual 2: Comportamento Demográfico

## 🛠️ 3. Decisões de Engenharia de Dados & Pipeline de ETL
O processo foi arquitetado de forma linear para garantir a rastreabilidade e auditabilidade de cada registro. Abaixo, detalho as justificativas técnicas para cada decisão de design:

### 📥 Passo 1: Extração Estruturada Nativa (Extract)
Em vez de utilizar métodos de alta abstração logo de início, optou-se pela abertura do arquivo via csv.DictReader do Python nativo.

O Motivo: O arquivo bruto possuía ponto e vírgulas sobressalentes (;;;;) ao final dos cabeçalhos, criando colunas fantasmas e inserindo espaços em branco invisíveis nos metadados. A extração controlada permitiu mapear e aplicar o .str.strip() em tempo de leitura, expurgando esses caracteres antes que eles disparassem exceções catastróficas de KeyError.

### 🧹 Passo 2: Higienização Avançada (Transform)
Tratamento de Nulos Mascarados: Foi detectado que o sistema de origem exportou erros de célula como o texto estático "#N/D". O Pandas interpreta isso como uma string normal, mascarando a falta de informação. O pipeline realiza a substituição forçada por np.nan, preenchendo as categorias ausentes com "Sem Categoria" de forma condicional para evitar distorções em BI.

Garantia de Unicidade: Registros idênticos redundantes foram removidos utilizando o método .drop_duplicates(),aximizando a precisão real de vendas.

Padronização Temporal: A coluna DATA foi convertida e tipada explicitamente para o formato do objeto datetime do Python (%d/%m/%Y), blindando a base contra inconsistências de ordenação cronológica.

### 📤 Passo 3: Carga (Load)
Os dados higienizados e validados são descarregados no arquivo df_limpo.csv com codificação universal utf-8 e separador ;, otimizado para ingestão direta em ferramentas de Data Vis como Power BI ou Tableau.

## 📊 4. Análise Exploratória de Dados & Insights Estratégicos
### A. Estatística Descritiva da Composição Familiar (CL_FHL)
Para compreender a estrutura socioeconômica dos compradores, a variável discreta correspondente ao número de filhos passou por uma análise estatística central e de dispersão:

Média Aritmética: Avaliação do ponto de equilíbrio populacional do cliente.

Mediana: Identificação exata do percentil 50% da amostra, minimizando o impacto de possíveis distorções (outliers).

Desvio Padrão: Mapeamento da variabilidade familiar. Uma dispersão controlada sinaliza homogeneidade no público comprador.

### B. Desempenho Operacional por Categoria de Produto
O agrupamento volumétrico revelou o ranking de faturamento por categoria, destacando quais setores sustentam o fluxo de caixa diário do varejo.

Insight Prático: A alta concentração observada nas primeiras barras do gráfico dita a estratégia de negociação de contratos logísticos: esses SKUs não podem sofrer ruptura de gôndola, pois funcionam como produtos de atração para a loja.

### C. Comportamento Demográfico por Estado Civil
Utilizando mapeamento de códigos de origem (CL_EC), os dados foram convertidos para classificações humanas reais (Casado, Solteiro, Divorciado, etc.) e plotados analiticamente.

## 🚨 5. Relatório de Auditoria: Detecção de Dados Sintéticos
Um achado crítico e de alto nível técnico deste projeto diz respeito à integridade comportamental dos dados. Na análise temporal e cruzamento de variáveis, percebeu-se que as proporções de vendas por categoria e as divisões por estado civil mantêm uma simetria matemática quase perfeita mês a mês.

Em um cenário de varejo real, o comportamento do consumidor é caótico e sazonal (influenciado por datas comemorativas, inflação e fatores climáticos). A constância estatística exata observada nesta base de dados é um forte indicador de que o dataset foi gerado artificialmente (dados sintéticos) ou inflado por algoritmos de simulação. Registrar essa anomalia demonstra o rigor analítico aplicado durante todo o projeto.