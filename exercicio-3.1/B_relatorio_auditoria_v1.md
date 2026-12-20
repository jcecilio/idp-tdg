# Auditoria v1 — Diagnóstico AS-IS do Seguro-Desemprego pela URA da CAIXA

**Assistente 2 (auditor):** Claude (Anthropic, modelo Opus 5.5), via Claude Code, com busca na web.
**Objeto:** `B_relatorio_assistente_v1.md`, produzido pelo assistente 1 (Gemini Deep Research).
**Data:** 20/12/2026.

**Prompt usado (modelo do tutorial):**

> Vou te enviar uma pesquisa que outro assistente de IA produziu sobre a OPERAÇÃO do serviço público Atendimento ao Seguro-Desemprego pela URA da Caixa. Faça uma AUDITORIA RIGOROSA. Identifique TODAS as falhas: erros factuais (cite o trecho); etapas de bastidor (backstage) omitidas; evidências físicas ou normativos relevantes que ficaram de fora; fail points não identificados; inferências mal-suportadas / fontes fracas. NÃO conte como falha questões cosméticas (formatação, estilo, ordem). Para cada falha, cite o trecho e justifique.

**Método.** Li a v1 inteira. Confrontei com fontes abertas as afirmações que sustentam as conclusões principais:
- o Decreto 13.135/2026;
- o horário do 0800 726 0207;
- a migração do Seguro-Defeso;
- o piso e o teto de 2026;
- o custo do 158 pelo celular;
- o acórdão do TCU sobre o defeso.

Também comparei a v1 com o Mapa de Atores do exercício 2.1, que deveria ter servido de contexto. As afirmações que não consegui checar estão marcadas como **[não verificado pela auditoria]**. Isso não quer dizer que estejam erradas.

**Legenda de gravidade:**
- **Alta:** muda uma conclusão do blueprint.
- **Média:** enfraquece uma camada ou um fail point.
- **Baixa:** é lacuna pontual.

---

## 1. Resumo da auditoria

A v1 é extensa e bem estruturada. Ela segue as oito etapas na ótica do cidadão, preenche as cinco camadas e trata das três linhas divisórias. Encontrei **22 falhas**, sem contar questões cosméticas. Elas se concentram em quatro problemas:

1. **Rótulos de evidência inflados.** Muitas afirmações aparecem como `[CONFIRMADO]`, mas se apoiam em relatos isolados, guias de terceiros ou dedução.
2. **Um fail point estrutural construído sobre um contrato que a própria v1 diz estar vencido.** É o Contrato 11/2021, usado para o fail point nº 7.
3. **Contexto obrigatório ignorado.** O Mapa de Atores do 2.1 não foi usado. Com isso, faltaram os grupos vulneráveis e as contradições com o mapa.
4. **Omissões de bastidor e de canais.** Faltam, por exemplo, o WhatsApp da CAIXA, a validação facial do CAIXA Tem e a acessibilidade.

O que está **correto e foi confirmado** pela auditoria:
- O Decreto 13.135, de 9/10/2026, revogou o Decreto 11.034/2022 e vigora desde 02/11/2026. Ele exige atendimento humano das 8h às 20h, todos os dias, e atendimento em até 20 segundos para 80% das chamadas, com no máximo 5 minutos para as demais.
- O atendimento humano do 0800 726 0207 funciona de segunda a sexta, das 8h às 21h, e aos sábados, das 10h às 16h.
- A gestão do Seguro-Defeso passou ao MTE em 01/11/2025 (MP 1.323/2025, convertida na Lei 15.399/2026).
- Em 2026, o piso é R$ 1.621,00 e o teto é R$ 2.518,65, vigentes desde 11/01/2026.
- O 158 é cobrado quando a ligação sai de celular.

---

## 2. Falhas identificadas

### A. Erros factuais e anacronismos

**AUD01. Fail point nº 7 apoiado em contrato vencido (Alta).**
- **Trecho:** "7º Termo de Apostilamento ao Contrato nº 11/2021 (vigente até 05/04/2026 e sucedido pela nova contratação quinquenal)". Mesmo assim, o fail point nº 7 é classificado como "Alta / Estrutural (permanente) [CONFIRMADO]".
- **Justificativa:** a própria v1 diz que o contrato de referência acabou em abril de 2026 e que a nova tabela tarifária não é pública (seção 6, lacuna 4). Ela não pode, ao mesmo tempo, afirmar como `[CONFIRMADO]` e "permanente" que o contrato vigente em dezembro de 2026 não remunera o atendimento humano. No máximo, é `[INFERIDO]` a partir do contrato anterior.

**AUD02. Leitura errada da tarifa "Telesserviços – URA" (Alta).**
- **Trecho:** "o contrato MTE–CAIXA precifica apenas o evento automatizado de URA (R$ 0,68/chamada) … sem tarifa específica para atendimento humano".
- **Justificativa:** o fato de a tabela do apostilamento não ter um item "atendimento humano" não prova que o transbordo humano não é remunerado. O item "Atendimento Canal de Telesserviços – URA" pode remunerar a chamada inteira, que entra pela URA e pode ser transbordada. Além disso, as centrais terceirizadas (Plansul e outras) são pagas pela CAIXA com recursos próprios, e não pelo MTE. A cadeia "tarifa baixa → incentivo à retenção eletrônica" é uma hipótese plausível, mas foi apresentada como fato. Ela aparece no resumo executivo, na tabela-síntese (E6) e nos fail points 1 e 7.

**AUD03. Acórdão 2828/2026 e número de 101.248 benefícios sem lastro verificável (Alta).**
- **Trecho:** "101.248 benefícios com indícios de desconformidade em revisão pelo INSS (Acórdão nº 2828/2026–TCU–Plenário)".
- **Justificativa:** a auditoria do TCU sobre o defeso noticiada em 14/10/2026 (Folha, Gazeta do Povo) fala em **até R$ 3 bilhões em pagamentos possivelmente indevidos em 2024**. A estimativa compara o número de beneficiários com a população de pescadores calculada pela PNAD Contínua. O TCU também deu ao MTE 60 dias para apresentar um plano. A v1 não cita nada disso e traz um número (101.248) que não encontrei. A referência 15 aponta para um PDF hospedado no Poder360, e não para o portal do TCU. **[não verificado pela auditoria]** quanto ao número do acórdão.

**AUD04. "Tensão regulatória" tratada como fato (Média).**
- **Trecho:** fail point nº 9, "Descompasso entre a janela humana do 0800 726 0207 … e o novo Decreto do SAC … [CONFIRMADO]".
- **Justificativa:** o próprio Decreto 13.135/2026 regulamenta o CDC para os fornecedores de serviços regulados pelo governo federal. A v1 reconhece, na Etapa 2, uma "zona cinzenta" sobre o enquadramento do 0800 726 0207. Se o enquadramento é incerto, o descompasso não pode ser `[CONFIRMADO]`. Deve ser `[INFERIDO]` e acompanhado do argumento contrário: o 0800 726 0207 executa uma política pública delegada (Lei 13.460/2017), enquanto o SAC bancário é o 0800 726 0101.

**AUD05. Número de beneficiários e valores de 2025 sem fonte localizável (Média).**
- **Trecho:** "7,85 milhões de beneficiários e R$ 56,96 bilhões em 2025"; "6.420.014 (81,78%)", "165.157 (2,10%)", "1.246.376 (15,88%)".
- **Justificativa:** nenhum desses números está ligado a uma referência específica, e o "painel" que os consolidaria não está no documento. São dados centrais para dimensionar a demanda e precisam de fonte primária (Relatório de Gestão do MTE ou Portal do FAT), com a página citada.

**AUD06. "Voz sintetizada" sem evidência (Baixa).**
- **Trecho:** "Locutor/voz sintetizada da URA CAIXA Cidadão [CONFIRMADO]".
- **Justificativa:** nenhuma fonte citada descreve a tecnologia de voz. Pode ser locução gravada. É uma evidência física, e a diferença importa para o blueprint: a voz gravada é estática, e a sintetizada permite respostas dinâmicas.

### B. Inferências mal-suportadas e fontes fracas

**AUD07. Rótulo `[CONFIRMADO]` aplicado a relatos isolados (Alta).**
- **Trechos:** "opção 1 para PIS/Benefícios do Trabalhador (com relato em fórum contábil de sequência 1 e depois 3…) [CONFIRMADO]"; "relato editorial (Exame) indicando tecla 9 → opção 1 … [CONFIRMADO]"; e "queixas recorrentes no Reclame Aqui … [CONFIRMADO]".
- **Justificativa:** um post em fórum ou uma matéria de guia confirma apenas que *alguém relatou* aquele caminho, em data incerta. Isso não confirma a árvore da URA vigente. Um punhado de reclamações também não confirma a recorrência. Pelas regras de evidência do próprio prompt, esses casos são `[INFERIDO]` ou `[NÃO VERIFICADO]`. O problema se espalha pela tabela-síntese e pelas oito etapas, e faz a v1 parecer mais sólida do que é.

**AUD08. Referências agrupadas que impedem a rastreabilidade (Média).**
- **Trecho:** referências 23 a 27, como "JORNAL DO BRASIL / CALTRAB / SIJUR / BARBIERI ADVOGADOS / LEX MAGISTER / VLV ADVOGADOS".
- **Justificativa:** cada referência junta até seis fontes de natureza diferente (imprensa, escritório de advocacia, calculadora online) sob um único número. Assim não dá para saber qual fonte sustenta qual afirmação. O Tema 1136 do STJ e a Nota Técnica SEI 558/2026, por exemplo, aparecem só nesses grupos. Isso não é cosmético: impede a auditoria.

**AUD09. Fontes secundárias usadas onde existe a primária (Média).**
- **Trecho:** "Segundo análise especializada do Centro de Experiência, o Decreto nº 13.135/2026 entrou em vigor em 02/11/2026 … [CONFIRMADO — via análise secundária]".
- **Justificativa:** o texto oficial está no Planalto (`d13135.htm`) e no Senado (norma 44154496). Os artigos citados (art. 3º § 3º, art. 6º I, art. 14, art. 15 I, art. 25) devem ser conferidos no texto oficial. O mesmo vale para a LGPD, citada por "lgpd-brasil.info" em vez do Planalto.

**AUD10. Custo do 158 apoiado em uma única fonte não oficial (Baixa).**
- **Trecho:** "segundo guia de assistência da Cáritas de Governador Valadares, a central Alô Trabalho 158 … cobra ligações de celular [CONFIRMADO]".
- **Justificativa:** a afirmação está correta, e outras fontes confirmam que a ligação é gratuita de telefone fixo e cobrada de celular. Mas ela sustenta o fail point nº 8, classificado como "Alta", e deveria vir da página oficial do serviço no gov.br.

**AUD11. Inferência sobre o "motor de roteamento orientado à retenção" (Média).**
- **Trecho:** "Lógica de roteamento URA voltada à retenção eletrônica [INFERIDO]", na tabela-síntese (E3).
- **Justificativa:** o rótulo está correto, mas a inferência depende da AUD02. Se a premissa econômica cai, não sobra evidência de que a árvore foi desenhada para reter o cidadão. A explicação alternativa, que a v1 não testa, é que a árvore é longa porque atende muitos programas (PIS, FGTS, Bolsa Família, Gás do Povo).

### C. Etapas de bastidor (backstage) omitidas

**AUD12. Processo de notificação e "acerto" no MTE sem detalhe (Alta).**
- **Trecho:** Etapa 8, "solicitação de acerto/agendamento na Plataforma Facilita".
- **Justificativa:** a v1 cita o Facilita, mas não descreve o bastidor de uma notificação. Faltam respostas a três perguntas: quem gera a notificação (a regra automática da Dataprev), como o cidadão fica sabendo e qual é o prazo para responder. É justamente o caso do "benefício suspenso" que leva à ligação. Sem isso, o backstage de E5 e E7 fica incompleto.

**AUD13. Fluxo de devolução de crédito rejeitado por banco de destino sem descrição (Média).**
- **Trecho:** "quando a conta informada … rejeita o crédito … o status permanece 'emitido'".
- **Justificativa:** a v1 não explica o que acontece depois da devolução. Faltam três respostas: se há reenvio automático para a Poupança Social Digital, em quanto tempo isso ocorre e se o MTE é avisado. Essa é a etapa oculta que decide se o cidadão precisa ligar.

**AUD14. Retaguarda N2 da própria CAIXA omitida (Média).**
- **Trecho:** Etapa 7, que fala de "atendente humano N1" e do "Portal de Demandas / SIRCA".
- **Justificativa:** a v1 pula do N1 direto para a interface CAIXA–MTE. Ela não pergunta se existe um N2 ou uma retaguarda interna da CAIXA para casos de pagamento (estorno, bloqueio, conta) nem qual é o prazo de retorno. Sem isso, não dá para decidir onde passa a Linha de Interação Interna na Etapa 7.

**AUD15. Validação de identidade no CAIXA Tem e na Poupança Social Digital omitida (Média).**
- **Trecho:** E1 e E8, "abertura automática de Conta Poupança Social Digital".
- **Justificativa:** para movimentar a conta digital, o cidadão precisa validar a identidade no app CAIXA Tem, com selfie e documento. Essa etapa de bastidor gera ligações quando falha, e a v1 não a menciona. **[não verificado pela auditoria]** quanto ao rito exato vigente.

### D. Evidências físicas, canais e normativos que ficaram de fora

**AUD16. Contexto obrigatório (Mapa de Atores do 2.1) não usado (Alta).**
- **Trecho:** "O documento do Mapa de Atores mencionado no escopo não foi anexado à solicitação [NÃO VERIFICADO]".
- **Justificativa:** a v1 foi honesta ao registrar a falta do anexo. Mesmo assim, deixou de cumprir uma exigência do prompt: usar os atores do mapa e apontar as contradições. Com isso, faltam atores que o mapa considera relevantes:
  - **A45**, idoso ou com baixo letramento digital;
  - **A46**, pessoa surda ou com deficiência de fala;
  - **A03**, pescador, como subgrupo de rota;
  - as **vozes críticas**: Procon, DPU e Justiça.

  A seção de "contradições" compara a v1 apenas com o recorte do prompt, e não com o mapa.

**AUD17. Acessibilidade tratada só como "linha separada" (Média).**
- **Trecho:** "existe linha telefônica apartada (0800 726 2492, 24h/7d) [CONFIRMADO]".
- **Justificativa:** a v1 não diz como funciona esse canal, que é texto ou TTY, nem se ele cobre o Seguro-Desemprego. Também não aponta o fail point de quem não consegue usar o teclado do telefone (DTMF) ou entender o menu. O Decreto 13.135/2026 e a Lei 13.146/2015 (Lei Brasileira de Inclusão) tratam de acessibilidade no atendimento, e a LBI não é citada.

**AUD18. Canais digitais concorrentes da URA omitidos (Média).**
- **Justificativa:** a v1 não menciona o **WhatsApp da CAIXA** nem o atendimento por chat nos apps. Esses canais disputam a demanda com a URA e mudam a decisão do cidadão já na Etapa 1. Também não menciona as **notificações push e os e-mails** da CTPS Digital, que são evidências físicas de E1 e E8. **[não verificado pela auditoria]** quanto à cobertura do Seguro-Desemprego no WhatsApp.

**AUD19. Protocolo de atendimento mal definido (Média).**
- **Trecho:** "protocolo falado (quando gerado)" e "ausência de confirmação pública de SMS/protocolo automático".
- **Justificativa:** a v1 deixa em aberto se o 0800 726 0207 gera protocolo. A Lei 13.460/2017 exige comprovante de recebimento das manifestações, e o decreto do SAC exige protocolo quando se aplica. O número de protocolo é uma evidência física central do blueprint, porque é com ele que o cidadão retoma o caso. A lacuna deveria ir para a seção 6 como pergunta para LAI ou cliente oculto, e não ficar diluída.

### E. Fail points não identificados

**AUD20. Queda da ligação sem retorno (Média).**
- **Justificativa:** a v1 cita o "retorno obrigatório em quedas" do novo decreto, mas não trata a queda da ligação durante a espera ou o transbordo como fail point do AS-IS. É um evento frequente em URAs e obriga o cidadão a recomeçar desde a Etapa 2. Deveria aparecer em E6 e E7.

**AUD21. Repetição de dados entre a URA e o N1 (Baixa).**
- **Trecho:** Etapa 7, "o cidadão repete CPF/PIS e dados cadastrais para validação".
- **Justificativa:** a v1 descreve a repetição, mas não a marca como fail point. Esse é um ponto clássico do blueprint: a informação coletada no frontstage automatizado não passa ao frontstage humano. Isso também mostra que a Linha de Interação Interna está partida dentro da própria CAIXA.

**AUD22. Priorização dos fail points incoerente com o recorte (Média).**
- **Trecho:** a lista da seção 5 põe em 2º lugar a "transição do Seguro-Defeso (INSS → MTE)".
- **Justificativa:** o prompt define o trabalhador formal como o caso principal e o pescador como subcaso. A v1 ordena os fail points "por impacto no cidadão", mas pôs um subcaso, que é 15,88% dos beneficiários pelos números dela, à frente de falhas que atingem 81,78%. A v1 deveria deixar explícito o critério de ordenação, juntando gravidade e alcance, ou separar a lista por público.

---

## 3. Síntese para a v2

| Tipo | Falhas | Ação esperada na v2 |
|---|---|---|
| Erros factuais e anacronismos | AUD01–AUD06 | Corrigir os rótulos, trocar a base contratual vencida ou marcá-la como histórica, e trazer fontes primárias para os números de 2025 e para o acórdão |
| Inferências e fontes fracas | AUD07–AUD11 | Reclassificar `[CONFIRMADO]` → `[INFERIDO]` onde couber, desagrupar as referências e citar os textos oficiais |
| Bastidor omitido | AUD12–AUD15 | Descrever a notificação, a devolução bancária, o N2 da CAIXA e a validação no CAIXA Tem, ou marcar como pendente |
| Evidências, canais e normativos | AUD16–AUD19 | Incorporar o Mapa de Atores do 2.1, a acessibilidade (LBI), os canais digitais concorrentes e o protocolo |
| Fail points novos | AUD20–AUD22 | Acrescentar a queda de ligação e a repetição de dados, e justificar a ordenação |

Para cada falha, a v2 deve **corrigir**, **defender com evidência** ou **marcar como pendente**, sem ignorar nenhuma.

---

## 4. Fontes consultadas pela auditoria (acesso em 20/12/2026)

1. Planalto — Decreto nº 13.135/2026: https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2026/decreto/d13135.htm
2. Senado — Decreto nº 13.135, de 9/10/2026: https://legis.senado.leg.br/norma/44154496/publicacao/44157502
3. Atlas Público — "Decreto 13.135 exige atendente humano das 8h às 20h no SAC": https://atlaspublico.com.br/noticias/decreto-13-135-exige-atendente-humano-das-8h-as-20h-no-sac-91850
4. Tecnoblog — "SAC terá de atender 80% das chamadas em até 20 segundos": https://tecnoblog.net/noticias/sac-tera-de-atender-80-das-chamadas-em-ate-20-segundos/
5. Brasil de Fato — "Novas regras do SAC entram em vigor", 02/11/2026: https://www.brasildefato.com.br/2026/11/02/novas-regras-do-sac-entram-em-vigor-com-exigencia-de-atendimento-humano/
6. CAIXA — Canais de atendimento: https://www.caixa.gov.br/atendimento/Paginas/default.aspx
7. Agência Gov — "Seguro-defeso passa a ser administrado pelo MTE", nov/2025: https://agenciagov.ebc.com.br/noticias/202511/seguro-defeso-passa-a-ser-administrado-pelo-ministerio-do-trabalho-e-emprego
8. Planalto — MP nº 1.323/2025: https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2025/Mpv/mpv1323.htm
9. CQCS / Folha — "Auditoria do TCU aponta possíveis pagamentos indevidos de R$ 3 bi no seguro-defeso", 14/10/2026: https://cqcs.com.br/noticia/auditoria-do-tcu-aponta-possiveis-pagamentos-indevidos-de-r-3-bi-no-seguro-defeso/
10. Gazeta do Povo — "TCU: pagamentos indevidos no seguro-defeso": https://www.gazetadopovo.com.br/economia/tcu-pagamentos-indevidos-seguro-defeso/
11. Agência Gov — "MTE reajusta valores do benefício seguro-desemprego", jan/2026: https://agenciagov.ebc.com.br/noticias/202601/mte-reajusta-valores-do-beneficio-seguro-desemprego
12. gov.br — "Buscar orientação trabalhista" (Alô Trabalho 158): https://www.gov.br/pt-br/servicos/buscar-orientacao-trabalhista
13. Mapa de Atores do exercício 2.1: `exercicio-2.1/C_mapa_atores.md`, neste repositório.
