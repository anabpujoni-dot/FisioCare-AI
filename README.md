# FisioCare AI

O **FisioCare AI** é um projeto desenvolvido para o Challenge Alura Agente com o objetivo de criar um assistente de IA capaz de responder perguntas utilizando documentos como base de conhecimento.

Como sou fisioterapeuta, escolhi desenvolver o projeto dentro de uma área que já conheço. A ideia foi criar o **FisioAI**, um assistente voltado para pacientes, familiares e cuidadores que tenham dúvidas sobre prevenção de quedas, mobilidade segura, dispositivos auxiliares de marcha e alguns cuidados relacionados à fisioterapia no ambiente domiciliar.

O projeto utiliza **RAG (Retrieval-Augmented Generation)** para buscar informações em materiais previamente selecionados antes de gerar as respostas. Dessa forma, as orientações relacionadas à saúde são baseadas nos documentos utilizados no projeto, em vez de depender apenas do conhecimento geral do modelo de IA.

> **Importante:** o FisioAI tem finalidade educativa e não substitui avaliação ou acompanhamento realizado por um profissional de saúde.

## Objetivo

O objetivo do projeto é facilitar o acesso a orientações de fisioterapia que podem ser úteis no dia a dia de pacientes, familiares e cuidadores.

Entre os assuntos que o FisioAI consegue abordar estão:

* prevenção de quedas dentro de casa;
* mobilidade e segurança durante a locomoção;
* uso de bengalas, andadores e muletas;
* cuidados domiciliares relacionados à fisioterapia.

No início da conversa, o agente pergunta se está falando com um **paciente, familiar ou cuidador**. Essa informação é mantida na memória da conversa para evitar que o agente repita a apresentação ou faça a mesma pergunta novamente.

## Como o projeto funciona

O projeto possui dois workflows principais desenvolvidos no **n8n**.

### Base de conhecimento

O primeiro workflow é responsável por carregar e indexar os documentos utilizados pelo FisioAI.

Antes disso, os PDFs são processados por um script em Python utilizando a biblioteca `pypdf`. O script extrai o texto dos documentos e gera arquivos `.txt`, que são utilizados pelo n8n.

Os textos são divididos em chunks e transformados em embeddings utilizando o modelo `gemini-embedding-001`.

Durante os testes, inicialmente utilizei uma única base vetorial para todos os documentos. Porém, perguntas gerais sobre prevenção de quedas estavam recuperando principalmente trechos da cartilha de bengalas e muletas.

Por isso, a base foi separada em três temas:

* **Prevenção de quedas** — `quedas_key`
* **Cuidados domiciliares** — `cuidados_key`
* **Dispositivos auxiliares de marcha** — `dispositivos_key`

Assim, o agente pode escolher a base mais relacionada à pergunta. Ele também pode consultar mais de uma quando os assuntos se relacionam, como em uma pergunta sobre segurança durante o banho.

### Chat do FisioAI

O segundo workflow é responsável pela conversa com o usuário.

De forma simplificada, o funcionamento é:

`Usuário → Chat Trigger → AI Agent → consulta à base adequada → recuperação dos trechos → resposta`

Também foi adicionada uma memória de sessão para que o FisioAI consiga considerar as mensagens anteriores da conversa.

## Tecnologias utilizadas

As principais tecnologias e ferramentas utilizadas no desenvolvimento foram:

- **n8n** — criação e execução dos workflows do agente;
- **Google Gemini** — modelo de linguagem utilizado pelo FisioAI;
- **Gemini Embeddings (`gemini-embedding-001`)** — geração dos embeddings dos documentos;
- **Simple Vector Store (n8n)** — armazenamento e recuperação dos trechos da base de conhecimento;
- **Simple Memory (n8n)** — manutenção do contexto durante a conversa;
- **Python** — processamento dos documentos utilizados como fonte;
- **pypdf** — extração do texto dos arquivos PDF;
- **Docker** — execução local do n8n;
- **Git e GitHub** — versionamento e disponibilização do projeto.

## Estrutura do projeto

```text
FisioCare-Ai/
│
├── base_conhecimento/
│   ├── pdfs/
│   └── textos_processados/
│
├── docs/
│   ├── especificacao.md
│   └── fontes.md
│
├── fluxo_n8n/
│   ├── FisioCare AI - Base de Conhecimento.json
│   └── FisioCare AI - Chat.json
│
├── scripts/
│   └── processar_pdfs.py
│
├── testes/
│   └── testes_rag.md
│
└── README.md
```

## Como executar o projeto

### Pré-requisitos

Para executar o FisioCare AI localmente, é necessário ter:

- Docker Desktop instalado;
- n8n em execução;
- Python 3 instalado;
- uma chave de API do Google Gemini;
- Git, caso queira clonar o repositório.

### 1. Obter o projeto

Clone este repositório ou faça o download dos arquivos para o computador.

### 2. Processar os documentos

Os PDFs utilizados como base de conhecimento estão na pasta:

`base_conhecimento/pdfs/`

O script responsável pela extração dos textos está em:

`scripts/processar_pdfs.py`

Na pasta raiz do projeto, execute:

```bash
python scripts/processar_pdfs.py
```

Os textos processados serão armazenados em:

`base_conhecimento/textos_processados/`

### 3. Importar os workflows no n8n

Os workflows exportados estão disponíveis na pasta:

`fluxo_n8n/`

Importe os dois arquivos JSON no n8n:

- `FisioCare AI - Base de Conhecimento.json`
- `FisioCare AI - Chat.json`

### 4. Configurar as credenciais

Configure no n8n uma credencial própria para acesso à API do Google Gemini.

As credenciais utilizadas durante o desenvolvimento não são disponibilizadas no repositório.

Após importar os workflows, selecione sua própria credencial nos nós do Google Gemini.

### 5. Disponibilizar os arquivos para o n8n

Os caminhos utilizados pelos nós `Read/Write Files from Disk` precisam apontar para os textos processados.

Caso o n8n esteja sendo executado em Docker, é necessário disponibilizar a pasta dos documentos para o container por meio de um volume e ajustar os caminhos dos arquivos de acordo com o ambiente utilizado.

### 6. Carregar a base de conhecimento

Execute primeiro o workflow:

`FisioCare AI - Base de Conhecimento`

Ele irá carregar os documentos, gerar os embeddings e preencher as três bases temáticas:

- `quedas_key`
- `cuidados_key`
- `dispositivos_key`

### 7. Executar o chat

Depois de carregar a base, abra o workflow:

`FisioCare AI - Chat`

Inicie uma nova sessão pelo Chat Trigger e converse com o FisioAI.

Exemplo:

> Olá!

O agente deverá se apresentar e perguntar se está conversando com um paciente, familiar ou cuidador.

## Exemplos de uso

Durante os testes, o FisioAI foi avaliado com perguntas relacionadas aos diferentes temas presentes na base de conhecimento.

### Prevenção de quedas

**Pergunta:**

> Meu pai idoso tem caído algumas vezes em casa. O que posso fazer para diminuir o risco de quedas?

**Exemplo de resposta:**

> Para ajudar a diminuir o risco de quedas do seu pai em casa, é muito importante organizar os ambientes e tomar alguns cuidados no dia a dia. Entre as orientações estão manter a casa bem iluminada, retirar tapetes soltos e fios das áreas de circulação, evitar pisos escorregadios e adotar comportamentos mais seguros durante as atividades diárias.

Nesse caso, o agente consultou a base `quedas_key`.

### Dispositivos auxiliares de marcha

**Pergunta:**

> Ele também usa bengala. Como sei se ela está na altura correta?

**Exemplo de resposta:**

> A altura da bengala deve ser ajustada para ficar na altura do quadril, mantendo o cotovelo levemente dobrado. A bengala deve ser utilizada no lado não afetado do corpo.

Nesse caso, o agente consultou a base `dispositivos_key`.

### Cuidados durante o banho

**Pergunta:**

> Meu pai precisa de ajuda para tomar banho. Quais cuidados devo ter para ajudá-lo com segurança?

**Exemplo de resposta:**

> Para ajudar seu pai a tomar banho com mais segurança, alguns cuidados importantes são instalar barras de apoio próximas ao chuveiro e ao vaso sanitário, evitar tapetes de tecido que possam deslizar e, quando necessário, utilizar uma cadeira firme e resistente para o banho sentado.

Nesse caso, o agente consultou as bases `cuidados_key` e `quedas_key`, combinando informações relacionadas aos cuidados domiciliares e à prevenção de quedas no banheiro.

As respostas completas desses e de outros testes estão registradas em [`testes/testes_rag.md`](testes/testes_rag.md).

## Arquitetura

A arquitetura do FisioCare AI é dividida em duas etapas principais: preparação da base de conhecimento e interação com o usuário.

```mermaid
flowchart TD

    A[Documentos PDF] --> B[Script Python + pypdf]
    B --> C[Textos processados]
    C --> D[n8n - Base de Conhecimento]

    D --> E[quedas_key]
    D --> F[cuidados_key]
    D --> G[dispositivos_key]

    E --> H[AI Agent]
    F --> H
    G --> H

    I[Usuário] --> J[Chat Trigger]
    J --> H

    K[Simple Memory] --> H
    L[Google Gemini] --> H

    H --> M[Resposta do FisioAI]
```

Durante a indexação, os documentos são divididos em chunks e transformados em embeddings. Durante a conversa, o AI Agent seleciona uma ou mais bases temáticas de acordo com a pergunta, recupera os trechos relevantes e utiliza essas informações como contexto para gerar a resposta.

## Evidências de funcionamento

### Workflow da base de conhecimento

O workflow de preparação da base processa os documentos e armazena os conteúdos em três bases vetoriais temáticas.

![Workflow da base de conhecimento](assets/workflow_base_conhecimento.png)

### Workflow do FisioAI

O workflow de chat integra o AI Agent ao Google Gemini, à memória da conversa e às bases vetoriais utilizadas para recuperação das informações.

![Workflow do FisioAI](assets/workflow_chat.png)

### Interação com o usuário

Ao iniciar uma nova conversa, o FisioAI se apresenta e identifica se está conversando com um paciente, familiar ou cuidador.

![Apresentação do FisioAI](assets/chat_apresentacao.png)

### Exemplo de resposta utilizando a base de conhecimento

No exemplo abaixo, o FisioAI responde a uma dúvida sobre o uso correto da bengala utilizando as informações recuperadas da base de dispositivos auxiliares de marcha.

![Exemplo de resposta do FisioAI](assets/chat_dispositivo_marcha.png)

## Deploy

O FisioCare AI foi implantado na Railway utilizando n8n e PostgreSQL.

O FisioAI está disponível por meio de um chat público, permitindo que o agente seja testado diretamente pelo navegador.

**Acesse o FisioAI:** [Abrir chat público do FisioAI](https://n8n-production-4ef8.up.railway.app/webhook/e7bb24dc-ffe2-472b-b6f7-ce7dd31b3912/chat)

### Exemplo do chat público em funcionamento

![FisioAI - início da conversa](assets/chat_publico_1.png)

![FisioAI - resposta sobre prevenção de quedas](assets/chat_publico_2.png)

![FisioAI - continuação da resposta](assets/chat_publico_3.png)