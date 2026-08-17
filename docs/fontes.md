# Fontes da Base de Conhecimento

A base de conhecimento do FisioCare AI foi construída a partir de materiais institucionais relacionados à saúde da pessoa idosa, prevenção de quedas, cuidados domiciliares e uso de dispositivos auxiliares de marcha.

Os documentos são utilizados como fonte para o sistema RAG (Retrieval-Augmented Generation), permitindo que o FisioAI recupere informações relevantes antes de gerar suas respostas.

## 1. Manual de Prevenção de Quedas

**Arquivo utilizado no projeto:** `manual_quedas_idoso.pdf`

**Instituição responsável:** Instituto de Assistência Médica ao Servidor Público Estadual (Iamspe) — Governo do Estado de São Paulo.

Material utilizado principalmente para orientações relacionadas à prevenção de quedas e segurança no ambiente domiciliar.

No sistema RAG, seu conteúdo é armazenado na base temática:

`quedas_key`

## 2. Manual para Cuidadores de Idosos

**Arquivo utilizado no projeto:** `manual_cuidadores.pdf`

**Instituição responsável:** Instituto de Assistência Médica ao Servidor Público Estadual (Iamspe) — Governo do Estado de São Paulo.

Material utilizado como referência para orientações sobre cuidados domiciliares e cuidados gerais relacionados à pessoa idosa.

No sistema RAG, seu conteúdo é armazenado na base temática:

`cuidados_key`

## 3. Orientações para uso de dispositivos auxiliares

**Arquivo utilizado no projeto:** `dispositivos_marcha_cartilha.pdf`

**Fonte institucional:** Hospital de Clínicas da Universidade Federal do Triângulo Mineiro (HC-UFTM/Ebserh).

**Elaboração:** Marcela Carvalho, Fabiana Moreira e Roberta Aniceto.

Material utilizado para orientações relacionadas ao uso seguro de dispositivos auxiliares de marcha, incluindo bengalas, andadores e muletas.

No sistema RAG, seu conteúdo é armazenado na base temática:

`dispositivos_key`

## Processamento dos documentos

Os documentos em PDF são processados por um script em Python utilizando a biblioteca `pypdf`.

O script extrai o conteúdo textual dos PDFs e gera arquivos `.txt`, que posteriormente são carregados no n8n.

Durante a indexação, os textos são divididos em chunks de aproximadamente 1000 caracteres, com sobreposição de 200 caracteres.

Os embeddings são gerados utilizando o modelo `gemini-embedding-001`.

Para melhorar a recuperação das informações, a base foi dividida em três domínios temáticos independentes:

- prevenção de quedas;
- cuidados domiciliares;
- dispositivos auxiliares de marcha.

O AI Agent seleciona uma ou mais dessas bases de acordo com o contexto da pergunta realizada pelo usuário.

## Referências

- Instituto de Assistência Médica ao Servidor Público Estadual (Iamspe). **Publicações de Saúde**.
- Instituto de Assistência Médica ao Servidor Público Estadual (Iamspe). **Manual para Cuidadores de Idosos**.
- Hospital de Clínicas da Universidade Federal do Triângulo Mineiro (HC-UFTM/Ebserh). **Orientações para uso de dispositivos auxiliares**.

## Observação

O FisioCare AI possui finalidade educativa. As informações fornecidas pelo assistente não substituem avaliação, diagnóstico ou acompanhamento realizado por profissionais de saúde.