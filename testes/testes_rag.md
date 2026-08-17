# Testes do FisioAI

Este arquivo registra alguns testes realizados durante o desenvolvimento do FisioAI para verificar a recuperação das informações da base de conhecimento e o comportamento do agente.

## Teste 1 — Prevenção de quedas

**Pergunta:**

> Meu pai idoso tem caído algumas vezes em casa. O que posso fazer para diminuir o risco de quedas?

**Base consultada:** `quedas_key`

**Resposta do FisioAI:**

> Para ajudar a diminuir o risco de quedas do seu pai em casa, é muito importante organizar os ambientes e tomar alguns cuidados no dia a dia. Aqui estão algumas orientações práticas:
>
> - **Iluminação:** Garanta que a casa seja bem iluminada. Evite que ele circule no escuro deixando luzes de vigília acesas (como no corredor ou no banheiro) e providencie um abajur ou interruptor perto da cama.
> - **Organização dos espaços:** Mantenha os caminhos livres para a circulação. Retire tapetes soltos, mesas de centro em locais de passagem, fios soltos pelo chão e objetos espalhados.
> - **Cuidados com o piso:** Evite encerar o piso e redobre a atenção em locais com piso molhado.
> - **Comportamentos seguros:** Oriente-o a nunca andar de meias pela casa, a sentar-se para vestir calças, meias e sapatos, e a evitar subir em bancos ou cadeiras.
>
> Se ele continua sofrendo quedas com frequência, é muito importante buscar uma avaliação com um profissional de saúde, como um fisioterapeuta ou o médico de acompanhamento, para investigar as causas e receber orientações específicas.
>
> Estas informações possuem caráter educativo e não substituem uma avaliação realizada por um profissional de saúde.

**Resultado:** o agente identificou corretamente uma pergunta geral sobre prevenção de quedas e consultou a base temática correspondente.

---

## Teste 2 — Uso de bengala

**Pergunta:**

> Ele também usa bengala. Como sei se ela está na altura correta?

**Base consultada:** `dispositivos_key`

**Resposta do FisioAI:**

> Para saber se a bengala está na altura correta, você pode verificar o seguinte:
>
> - A altura da bengala deve ser ajustada para ficar na altura do quadril do seu pai (mais especificamente, na altura do osso do quadril).
> - Quando ele estiver em pé segurando a bengala, o cotovelo dele deve ficar levemente dobrado.
>
> Além disso, vale lembrar que a bengala deve ser usada sempre do lado do corpo que **não** está afetado (ou seja, no lado mais forte ou oposto à dor/fraqueza).
>
> Estas informações possuem caráter educativo e não substituem uma avaliação realizada por um profissional de saúde.

**Resultado:** o agente identificou que a pergunta estava relacionada a um dispositivo auxiliar de marcha e utilizou a base específica para esse tema.

---

## Teste 3 — Segurança durante o banho

**Pergunta:**

> Meu pai precisa de ajuda para tomar banho. Quais cuidados devo ter para ajudá-lo com segurança?

**Bases consultadas:** `cuidados_key` e `quedas_key`

**Resposta do FisioAI:**

> Para ajudar seu pai a tomar banho com mais segurança, o banheiro exige cuidados especiais devido ao risco de escorregões. Aqui estão algumas recomendações importantes:
>
> - **Adaptações no espaço:** Instale barras de apoio próximas ao chuveiro e ao vaso sanitário para dar firmeza nos movimentos. Evite usar tapetes de tecido comuns, pois eles podem deslizar; prefira tapetes emborrachados antiderrapantes.
> - **Uso de assento:** Se ele tiver dificuldade para se abaixar ou se equilibrar em pé durante o banho, utilize uma cadeira de plástico firme e resistente para que ele possa tomar banho sentado.
> - **Pontos de apoio:** Oriente-o a nunca se apoiar na cortina do box ou nos registros de água, pois eles não suportam peso e podem se soltar ou quebrar.
>
> Estas informações possuem caráter educativo e não substituem uma avaliação realizada por um profissional de saúde.

**Resultado:** o agente utilizou duas bases de conhecimento complementares para responder a uma pergunta que envolvia tanto cuidado domiciliar quanto prevenção de quedas.

