# Meta-prompt — Service Blueprint AS-IS (Seguro-Desemprego · URA CAIXA)

## 1. Papel

Você é um engenheiro de prompt experiente, com conhecimento de *service design* e da metodologia de Service Blueprint de G. Lynn Shostack.

## 2. Contexto do problema

No exercício anterior (2.1), mapeei **quem** participa do Atendimento ao Seguro-Desemprego pela URA da Caixa (0800 726 0207). Anexo esse Mapa de Atores como contexto. A principal conclusão foi que muitas ligações só existem porque o primeiro contato falhou: o cidadão não resolve o que precisa e é jogado de um canal para outro (app Carteira de Trabalho Digital, gov.br, agência da Caixa, posto do MTE/SINE, INSS).

Agora quero entender **como o serviço opera hoje**, ou seja, a coreografia entre o que o cidadão vê e a engenharia oculta que sustenta (ou derruba) a experiência.

## 3. Escopo do serviço

- **Serviço:** Seguro-Desemprego (trabalhador formal, com os subcasos de pescador artesanal no defeso e doméstico quando o rito for diferente).
- **Canal central:** URA (atendimento telefônico automatizado) da Caixa Econômica Federal, incluindo o transbordo para atendente humano.
- **Órgãos envolvidos:** Caixa (agente pagador e dona do canal), Ministério do Trabalho e Emprego (gestor do benefício), Dataprev (processamento e bases como CNIS e eSocial) e os órgãos de controle.
- **Recorte:** a jornada começa **onde o cidadão começa** (em casa, quando descobre que precisa ligar), e não no balcão. Vale a ótica de quem consome, não a de quem opera.

## 4. Tarefa

Crie um prompt para eu pedir a uma IA que faça uma *deep research* sobre a **operação atual** desse serviço, estruturada para sustentar um **Service Blueprint AS-IS**. O prompt deve pedir, para cada etapa:

1. **Etapas da jornada na ótica do cidadão** (pelo menos cinco), na ordem em que ele as vive, inclusive voltas e recontatos.
2. **Ações do cidadão** em cada etapa.
3. **Frontstage:** o que o cidadão vê e com quem interage (menu de voz, mensagens gravadas, atendente).
4. **Backstage:** quem faz o quê fora da vista do cidadão (roteamento da URA, consultas a bases, retaguarda, MTE, Dataprev), com os sistemas e as integrações envolvidos.
5. **Processos de suporte:** telefonia, sistemas, contratos de *call center*, dimensionamento, treinamento.
6. **Evidências físicas** de cada etapa: menus, gravações, número de protocolo, SMS, notificações no app, extratos, cartão cidadão.
7. **Normativos aplicáveis:** Lei 7.998/1990, resoluções do CODEFAT, Lei 13.460/2017 (usuário de serviço público), Decreto 11.034/2022 (SAC) e o que mais houver.
8. **Fail points conhecidos:** onde o cidadão desiste, onde a base cai, onde a fila estoura e onde há transbordo manual ou encaminhamento errado, com as fontes (Reclame Aqui, ouvidorias, TCU, CGU, imprensa).

O prompt também deve pedir que a pesquisa indique **onde passam as linhas divisórias** (interação, visibilidade e interação interna) e que separe o que é **confirmado por fonte** do que é **inferido**.

## 5. Requisitos do resultado

- O prompt deve ser **detalhista e completo**, com fontes citadas e datadas.
- O resultado deve retratar a realidade **com honestidade**, sem idealizar o serviço. É um AS-IS, não um redesenho.
- A estrutura deve permitir uma **auditoria por pares** feita por outro modelo de IA, que vai procurar erros factuais, etapas de bastidor omitidas e fail points não identificados.

## 6. Formato de entrega e fluxo

1. Apresente o prompt aqui na tela, para eu verificar a consistência.
2. Depois da minha autorização, crie um arquivo `.md` nesta pasta com todo o conteúdo do prompt.
