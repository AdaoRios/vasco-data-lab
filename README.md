# Vasco Data Lab 💢🔎

**Análise de dados, desempenho esportivo e inteligência de elenco do Club de Regatas Vasco da Gama.**

> Um projeto prático de análise de dados esportivos, desenvolvido como preparação para uma oportunidade de estágio em Engenharia de Performance na Serena.

---

## 1. Sobre o projeto

O **Vasco Data Lab** é um projeto de análise de dados esportivos que tem como objetivo estudar o desempenho coletivo e individual do Vasco da Gama, utilizando dados de partidas, equipes e jogadores para gerar informações relevantes sobre performance e composição de elenco.

A proposta é desenvolver uma solução de análise que permita explorar o desempenho do Vasco em suas competições, compará-lo com outros clubes e avaliar individualmente seus atletas.

O projeto também possui um objetivo de desenvolvimento profissional: aplicar conceitos e ferramentas de Engenharia de Dados, Análise de Dados e Inteligência de Performance ao contexto do futebol, construindo um projeto prático que contribua para a preparação para uma oportunidade de estágio em **Engenharia de Performance na Serena**.

A ideia é aproximar o aprendizado de situações reais encontradas no ambiente profissional de performance esportiva, trabalhando com coleta, tratamento, integração, análise e interpretação de dados.

### Propósito

Transformar dados esportivos em informações que possam apoiar avaliações de desempenho e decisões relacionadas ao futebol.

O projeto pretende explorar questões como:

- Quais indicadores estatísticos estão relacionados ao desempenho coletivo de uma equipe?
- Como o Vasco se comporta em comparação aos demais clubes?
- Quais jogadores apresentam melhor desempenho individual?
- Quais atletas possuem maior contribuição ofensiva e defensiva?
- Como comparar jogadores que atuam na mesma posição?
- Quais posições do elenco apresentam carências?
- Como identificar e avaliar potenciais reforços utilizando indicadores estatísticos?

O foco inicial será o Vasco da Gama, mas os dados de outros clubes e das competições serão utilizados sempre que necessários para contextualizar as análises.

## 2. Funcionalidades e análises planejadas

As funcionalidades representam os resultados que pretendemos construir ao longo do projeto. Elas serão implementadas progressivamente, conforme a disponibilidade e a qualidade dos dados.

### 2.1. Análise coletiva

Avaliação do desempenho do Vasco nas competições, utilizando estatísticas das partidas e indicadores das equipes.

Funcionalidades previstas:

- Análise de resultados e aproveitamento.
- Desempenho ofensivo e defensivo.
- Comparação estatística com outros clubes.
- Análise de gols marcados e sofridos.
- Avaliação de finalizações, posse de bola, passes e outros indicadores disponíveis.
- Identificação de tendências ao longo da temporada.
- Investigação de estatísticas associadas aos resultados das partidas.

### 2.2. Análise individual

Avaliação estatística dos jogadores, considerando suas características, posições e participação nas partidas.

Funcionalidades previstas:

- Perfil estatístico individual dos atletas.
- Análise de minutos jogados e participações.
- Avaliação de gols e assistências.
- Análise de passes, finalizações e ações defensivas.
- Comparação entre jogadores da mesma posição.
- Análise de desempenho por partida e ao longo da temporada.
- Comparação entre titulares e reservas.
- Construção de indicadores individuais de performance.

### 2.3. Inteligência de elenco

Utilização dos indicadores coletados e desenvolvidos para avaliar a composição do elenco e identificar oportunidades de melhoria.

Funcionalidades previstas:

- Mapeamento do elenco por posição.
- Identificação de posições com possíveis carências.
- Avaliação do equilíbrio entre setores.
- Comparação de atletas com funções semelhantes.
- Identificação de potenciais reforços.
- Comparação entre jogadores do elenco e possíveis contratações.
- Desenvolvimento de critérios estatísticos para avaliação de atletas.

### 2.4. Visualização e relatórios

Apresentação dos resultados por meio de ferramentas de visualização de dados.

Funcionalidades previstas:

- Dashboards de desempenho coletivo.
- Painéis de estatísticas individuais.
- Comparativos entre equipes e jogadores.
- Indicadores de desempenho por posição.
- Relatórios de inteligência de elenco.
- Visualizações que facilitem a interpretação dos resultados.

## 3. Tecnologias e ferramentas

O projeto será desenvolvido utilizando ferramentas voltadas à coleta, manipulação, armazenamento, análise e visualização de dados.

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal para desenvolvimento e processamento dos dados. |
| Requests | Comunicação com APIs e coleta de dados. |
| python-dotenv | Gerenciamento seguro de variáveis de ambiente e credenciais. |
| Pandas | Manipulação, limpeza e transformação de dados. |
| NumPy | Operações numéricas e cálculos estatísticos. |
| Matplotlib | Visualização de dados. |
| Seaborn | Visualizações e exploração estatística. |
| Jupyter Notebook | Análise exploratória e experimentação. |
| SQLite | Armazenamento e organização dos dados em banco relacional. |
| SQL | Consultas, relacionamentos e extração de informações. |
| Power BI | Desenvolvimento de dashboards e relatórios interativos. |
| Git e GitHub | Versionamento, documentação e gerenciamento do projeto. |

As ferramentas serão incorporadas gradualmente, conforme as necessidades de cada etapa.

## 4. Fontes de dados

A estratégia inicial é combinar diferentes fontes para construir uma base de dados que contemple tanto o desempenho coletivo quanto o individual.

### API-Football

Documentação: https://www.api-football.com/documentation-v3

Será utilizada para consultar informações sobre:

- Clubes e competições.
- Elencos e jogadores.
- Estatísticas individuais.
- Estatísticas por partida.
- Informações complementares sobre equipes e atletas.

O acesso será realizado por meio de requisições HTTP utilizando Python e a biblioteca Requests.

**Limitações identificadas:** a conta gratuita utilizada no desenvolvimento possui limite de 100 requisições por dia. Em dezembro de 2026, uma consulta à temporada 2026 retornou uma restrição de acesso, indicando disponibilidade das temporadas entre 2022 e 2024 para o plano utilizado.

A cobertura de cada endpoint e temporada deverá ser verificada antes de definir sua utilização nas análises.

### Kaggle — Campeonato Brasileiro de Futebol

Dataset: https://www.kaggle.com/datasets/adaoduque/campeonato-brasileiro-de-futebol

Será utilizado como fonte complementar, principalmente para análises coletivas e históricas.

O dataset disponibiliza arquivos CSV relacionados a partidas, resultados, gols, cartões e estatísticas de clubes.

A proposta é utilizar os dados do Campeonato Brasileiro para contextualizar o desempenho coletivo do Vasco e complementar essas informações com dados individuais provenientes da API-Football ou de outras fontes, caso necessário.

A estrutura, a cobertura temporal e as colunas disponíveis deverão ser inspecionadas antes da definição dos dados que serão utilizados.

### Estratégia de integração

A combinação das fontes permitirá explorar diferentes níveis de análise:

- **Coletivo:** resultados, desempenho das equipes e estatísticas das partidas.
- **Individual:** desempenho e participação dos jogadores.
- **Integrado:** relação entre desempenho individual, coletivo e resultados esportivos.

A integração exigirá padronização de nomes, identificadores, equipes, competições e temporadas.

Não se deve presumir que registros de fontes diferentes correspondam ao mesmo jogador ou clube sem validação.

## 5. Arquitetura planejada

O fluxo de dados previsto é:

**Fontes de dados → Python → Tratamento e integração → SQLite → Power BI**

As fontes de dados serão consultadas por meio de APIs e arquivos CSV.

O Python será responsável pela coleta, limpeza, transformação e integração dos dados. Após o tratamento, as informações serão organizadas em um banco SQLite, que servirá como base para consultas e análises.

Por fim, o Power BI será utilizado para desenvolver dashboards e apresentar os indicadores construídos.

A arquitetura poderá evoluir conforme as necessidades técnicas e analíticas identificadas durante o desenvolvimento.

## 6. Etapas de desenvolvimento

O projeto será desenvolvido de forma incremental, dividido em cinco grandes etapas.

### Etapa 1 — Preparação do ambiente e exploração das fontes

Configurar o ambiente de desenvolvimento, conhecer as fontes de dados disponíveis e validar a viabilidade de coleta.

Atividades:
- Configuração do repositório e ambiente Python.
- Instalação e gerenciamento de dependências.
- Configuração de credenciais e variáveis de ambiente.
- Exploração da documentação da API-Football.
- Testes de requisições e autenticação.
- Identificação dos clubes, jogadores e competições.
- Inspeção dos datasets disponíveis.
- Avaliação da cobertura e das limitações das fontes.

### Etapa 2 — Coleta e integração dos dados

Desenvolver os processos de extração e construir uma base integrada.

Atividades:
- Implementar rotinas de coleta utilizando Python.
- Importar e explorar os arquivos CSV.
- Coletar informações de equipes, partidas e jogadores.
- Padronizar os dados provenientes das diferentes fontes.
- Identificar e tratar inconsistências.
- Integrar as informações coletivas e individuais.

### Etapa 3 — Tratamento e armazenamento

Organizar os dados para permitir consultas e análises consistentes.

Atividades:
- Limpeza e transformação dos dados com Pandas.
- Definição do modelo relacional.
- Criação do banco de dados SQLite.
- Desenvolvimento de consultas SQL.
- Implementação de processos de atualização.
- Validação da qualidade e consistência dos dados.

### Etapa 4 — Análise exploratória e indicadores de performance

Investigar os dados e desenvolver indicadores que permitam avaliar o desempenho esportivo.

Atividades:
- Análise exploratória dos dados.
- Análise estatística do desempenho coletivo.
- Comparação entre equipes.
- Avaliação individual dos jogadores.
- Comparação de atletas por posição.
- Investigação de indicadores ofensivos e defensivos.
- Identificação de tendências e padrões de desempenho.

### Etapa 5 — Visualização e inteligência de elenco

Transformar as análises em ferramentas de apoio à interpretação e tomada de decisão.

Atividades:
- Desenvolvimento de dashboards no Power BI.
- Construção de indicadores e relatórios.
- Comparação entre jogadores e posições.
- Identificação de carências no elenco.
- Avaliação estatística de potenciais reforços.
- Apresentação dos resultados e conclusões.

## 7. Estado atual do projeto

<text>**Etapa atual: 1 — Preparação do ambiente e exploração das fontes.**</text>

O ambiente inicial de desenvolvimento está configurado e a comunicação com a API-Football já foi validada.

### Concluído

- [x] Criação do repositório no GitHub.
- [x] Clonagem do repositório no ambiente local.
- [x] Configuração do ambiente virtual Python (`.venv`).
- [x] Criação do `requirements.txt`.
- [x] Instalação das dependências iniciais.
- [x] Configuração do `.gitignore`.
- [x] Configuração da chave da API-Football utilizando `.env`.
- [x] Primeira requisição HTTP ao endpoint `/status`.
- [x] Validação da autenticação e identificação das limitações do plano gratuito.
- [x] Identificação do Vasco da Gama na API-Football.
- [x] Identificação do ID do Vasco na API: **133**.
- [x] Identificação do dataset do Campeonato Brasileiro no Kaggle como fonte complementar.

### Em andamento

- [ ] Validar o acesso às estatísticas individuais dos jogadores.
- [ ] Investigar a disponibilidade de dados por temporada e competição.
- [ ] Avaliar a possibilidade de combinar os dados da API-Football com o dataset do Kaggle.
- [ ] Inspecionar a estrutura e a cobertura temporal dos arquivos CSV.

### Próximas atividades

1. Testar o endpoint `/players` para o Vasco (ID 133), utilizando uma temporada permitida pelo plano gratuito, inicialmente 2024.
2. Verificar quais estatísticas individuais são retornadas e se existe paginação.
3. Investigar a disponibilidade de dados de temporadas mais recentes em outras fontes.
4. Avaliar a estrutura dos arquivos CSV do Kaggle.
5. Definir quais fontes serão utilizadas para cada tipo de análise.
6. Encerrar a exploração das fontes e iniciar a implementação dos processos de coleta.

**Marco atual:** primeira conexão com a API-Football realizada e identificação do Vasco concluída. Ainda não existe um pipeline de coleta, banco de dados ou dashboard implementado.

## 8. Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git instalado.
- Uma chave de API-Football para executar as consultas à API.

### Clonar o repositório

```bash
git clone https://github.com/AdaoRios/vasco-data-lab.git
cd vasco-data-lab
```

### Criar o ambiente virtual

```bash
python -m venv .venv
```

### Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Caso a política de execução do PowerShell bloqueie o comando, liberar a execução somente na sessão atual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Instalar as dependências

```bash
pip install -r requirements.txt
```

### Configurar as credenciais

Criar um arquivo `.env` na raiz do projeto:

```env
API_FOOTBALL_KEY=sua_chave_aqui
```

O arquivo `.env` é utilizado para armazenar credenciais localmente. Ele não deve ser enviado ao GitHub.

### Executar o script de teste

```powershell
python teste_api.py
```

## 9. Estrutura atual do repositório

```text
vasco-data-lab/
├── .venv/              # Ambiente virtual (não versionado)
├── .env                # Credenciais locais (não versionado)
├── .gitignore          # Arquivos ignorados pelo Git
├── README.md           # Documentação central do projeto
├── requirements.txt    # Dependências Python
└── teste_api.py        # Script inicial de exploração da API
```

A estrutura será reorganizada conforme os módulos de coleta, processamento, armazenamento e análise forem implementados.

## 10. Diretrizes de desenvolvimento

Para manter a organização, a consistência e a qualidade do projeto, serão adotadas as seguintes diretrizes:

- Desenvolver de forma incremental, validando cada etapa antes de avançar.
- Priorizar a compreensão dos conceitos e das decisões técnicas, não apenas a implementação.
- Documentar fontes, limitações, transformações e critérios utilizados.
- Evitar chamadas desnecessárias às APIs, respeitando os limites de requisição.
- Nunca versionar chaves, tokens ou credenciais.
- Validar a qualidade e a consistência dos dados antes de utilizá-los nas análises.
- Manter o Git atualizado com commits que representem etapas concretas do desenvolvimento.
- Não assumir que uma fonte possui determinado dado ou cobertura sem realizar testes.
- Preservar a rastreabilidade das fontes e dos processos de transformação.

### Direcionamento profissional

O desenvolvimento do Vasco Data Lab deve considerar seu propósito de preparação para o estágio em Engenharia de Performance na Serena.

As decisões técnicas e analíticas devem priorizar o aprendizado e a aplicação de competências relevantes para a área, indo além da simples coleta e visualização de estatísticas.

Sempre que possível, as etapas devem reproduzir desafios próximos aos encontrados em um ambiente profissional de análise de performance esportiva:

- Trabalhar com dados de diferentes fontes.
- Avaliar qualidade, consistência e confiabilidade dos dados.
- Construir indicadores de desempenho.
- Investigar padrões e tendências esportivas.
- Comparar atletas considerando posição, função e contexto.
- Transformar dados em informações relevantes.
- Comunicar resultados e conclusões fundamentadas.

O objetivo final é desenvolver um projeto consistente, tecnicamente estruturado e analiticamente relevante, que também possa ser apresentado como evidência prática das competências desenvolvidas durante a preparação.

### Versionamento

As alterações devem ser registradas por meio de commits descritivos, representando funcionalidades, correções ou etapas concluídas.

Exemplo:

```bash
git add README.md requirements.txt .gitignore
git commit -m "docs: document project scope and initial setup"
git push origin main
```

---

**Vasco Data Lab — transformando dados em inteligência de performance.**