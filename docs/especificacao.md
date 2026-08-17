# Especificação do FisioCare AI

## 1. Visão geral

O FisioCare AI é um projeto de assistente virtual desenvolvido para fornecer orientações educativas relacionadas à fisioterapia no ambiente domiciliar.

O assistente, chamado **FisioAI**, foi pensado principalmente para pacientes, familiares e cuidadores e utiliza uma base de conhecimento documental para fundamentar suas respostas.

O projeto utiliza uma arquitetura RAG (Retrieval-Augmented Generation), permitindo que o modelo consulte informações relevantes da documentação antes de elaborar uma resposta.

---

## 2. Objetivo

O FisioAI tem como objetivo fornecer orientações educativas sobre:

- prevenção de quedas;
- mobilidade segura;
- dispositivos auxiliares de marcha;
- cuidados domiciliares relacionados à fisioterapia.

O sistema não substitui avaliação ou acompanhamento realizado por profissionais de saúde.

---

## 3. Público-alvo

O assistente foi desenvolvido principalmente para:

- pacientes;
- familiares;
- cuidadores.

No início da conversa, o FisioAI identifica o perfil do usuário para manter uma comunicação adequada durante a interação.

---

## 4. Funcionamento da conversa

Ao iniciar uma nova conversa, o FisioAI:

1. apresenta-se brevemente;
2. informa sua finalidade;
3. pergunta se o usuário é paciente, familiar ou cuidador;
4. utiliza essa informação durante o restante da conversa.

A memória da sessão permite manter o contexto e evita que o assistente repita sua apresentação a cada mensagem.

---

## 5. Base de conhecimento

As respostas relacionadas à saúde são fundamentadas em documentos previamente selecionados e processados.

A base foi dividida em três domínios temáticos:

### Prevenção de quedas

**Chave da base:** `quedas_key`

Utilizada para perguntas relacionadas a:

- prevenção de quedas;
- fatores de risco;
- segurança no ambiente domiciliar;
- adaptações ambientais.

### Cuidados domiciliares

**Chave da base:** `cuidados_key`

Utilizada para perguntas relacionadas a:

- cuidados com a pessoa idosa;
- auxílio nas atividades do dia a dia;
- segurança e mobilidade no domicílio;
- orientações destinadas a familiares e cuidadores.

### Dispositivos auxiliares de marcha

**Chave da base:** `dispositivos_key`

Utilizada para perguntas relacionadas a:

- bengalas;
- andadores;
- muletas;
- ajuste e posicionamento dos dispositivos;
- segurança durante sua utilização.

O AI Agent pode consultar mais de uma base quando a pergunta envolver diferentes temas.

---

## 6. Processamento dos documentos

Os documentos originais são armazenados em formato PDF.

Um script desenvolvido em Python utiliza a biblioteca `pypdf` para:

1. localizar os arquivos PDF;
2. extrair o conteúdo textual;
3. gerar arquivos `.txt`;
4. disponibilizar os textos para indexação no n8n.

Os textos são divididos em chunks de aproximadamente **1000 caracteres**, com **200 caracteres de sobreposição**.

---

## 7. Embeddings e recuperação

Os embeddings são gerados utilizando:

`gemini-embedding-001`

Cada domínio temático possui seu próprio Simple Vector Store.

Durante uma pergunta, o AI Agent identifica qual ferramenta é relevante para o contexto e realiza a recuperação dos trechos relacionados à dúvida.

Cada ferramenta recupera até **4 documentos/chunks relevantes** por consulta.

Quando necessário, mais de uma ferramenta pode ser utilizada na mesma interação.

---

## 8. Modelo de linguagem

O FisioAI utiliza um modelo da família Google Gemini por meio da integração disponível no n8n.

O modelo recebe:

- a pergunta do usuário;
- o contexto da conversa;
- as instruções definidas no System Prompt;
- os trechos recuperados da base de conhecimento.

A partir dessas informações, gera uma resposta em linguagem simples e adequada ao público leigo.

---

## 9. Memória

O workflow utiliza o **Simple Memory** do n8n.

A memória é vinculada ao `sessionId` da conversa e permite preservar informações do contexto recente, como o perfil informado pelo usuário e mensagens anteriores.

---

## 10. Segurança

O FisioAI possui limites definidos no System Prompt.

O assistente não deve:

- realizar diagnósticos;
- interpretar exames;
- indicar medicamentos;
- alterar tratamentos;
- prescrever exercícios individualizados;
- inventar informações;
- apresentar suposições como fatos;
- fornecer recomendações de saúde não sustentadas pela base de conhecimento.

Quando não encontra informações suficientes para responder com segurança, deve informar essa limitação e, quando apropriado, orientar a procura por um profissional de saúde.

Quando fornece orientações relacionadas à saúde, inclui o aviso:

> Estas informações possuem caráter educativo e não substituem uma avaliação realizada por um profissional de saúde.

---

## 11. Tecnologias utilizadas

- **n8n** — criação e orquestração dos workflows;
- **Google Gemini** — modelo de linguagem;
- **Gemini Embeddings** — geração de representações vetoriais;
- **Simple Vector Store** — indexação e recuperação dos trechos da base de conhecimento;
- **Python** — processamento dos arquivos PDF;
- **pypdf** — extração de texto dos documentos;
- **Docker** — execução local do n8n;
- **Git/GitHub** — versionamento e documentação do projeto.

---

## 12. Arquitetura resumida

O projeto utiliza dois workflows principais:

### Base de Conhecimento

Responsável por:

`PDF → extração de texto → carregamento → divisão em chunks → embeddings → Vector Stores temáticos`

### Chat

Responsável por:

`Usuário → Chat Trigger → AI Agent → seleção da base temática → recuperação de contexto → geração da resposta`

O AI Agent também utiliza memória de sessão para preservar o contexto da conversa.