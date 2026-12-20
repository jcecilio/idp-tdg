▗ ▗   ▖ ▖  Claude Code v2.1.353
           Opus 5.5 · Claude Max
 ▘▘   ▝▝   ~/idp-tdg/exercicio-3.1


❯  /grill-me                                                                    
                                                                                
    Quero elaborar conceitualmente um Service Blueprint AS-IS da jornada        
    "Atendimento ao Seguro-Desemprego pela URA da Caixa". Considere como        
    contexto o artefato @B_relatorio_assistente_v3.md. Siga a metodologia de    
  Service                                                                       
    Blueprint de Shostack: camadas (Evidências Físicas, Ações do Cidadão,       
    Frontstage, Backstage, Processos de Suporte), as linhas divisórias          
    (interação, visibilidade, interação interna) e os fail points.              
  ⎿  Referenced B_relatorio_assistente_v3.md (not read: too large, 65.6KB)

⏺ Skill(grilling)
  ⎿  Loaded skill

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Li o relatório v3, principalmente a tabela-síntese (Seção 2), as linhas
  divisórias (Seção 4), os fail points (Seção 5) e as lacunas (Seção 6). Antes
  de desenhar, precisamos fechar as decisões de base. As de camadas, linhas e
  fail points dependem destas.

  Rodada 1: escopo e moldura

  ❓ Q1 - Organização focal (de quem é o serviço?): Num blueprint, o que fica em
  Backstage e o que fica em Processos de Suporte depende de quem é a
  organização que presta o serviço. O relatório mistura as duas leituras. Por
  exemplo, na E1 o cruzamento CNIS/eSocial da Dataprev e o lote semanal do MTE
  aparecem no Backstage. Há duas opções:
  - (a) A CAIXA é a organização focal. Backstage = só ações internas da CAIXA
    (URA, N1, terceirizadas, sistema interno de consulta). MTE, Dataprev,
    Receita Federal e bancos terceiros ficam em Processos de Suporte, abaixo da
    Linha de Interação Interna.
  - (b) O serviço público como um todo (MTE + Dataprev + CAIXA). Tudo vira
    Backstage, e Suporte fica só para contratos, normas e TI.

  ➡️ (a). O título é "pela URA da Caixa", e o fail point nº 1 (jogo de empurra
  entre CAIXA e MTE) só aparece com clareza se a fronteira entre instituições
  coincidir com a Linha de Interação Interna. Na opção (b), esse fail point fica
  escondido dentro de uma única camada.

  ---

  ❓ Q2 - Um cenário só ou a jornada genérica?: Shostack desenha o blueprint de
  um roteiro concreto. A tabela atual soma vários motivos de contato na mesma
  coluna: divergência CNIS, parcela emitida e não creditada, bloqueio cadastral,
  validação facial. Vamos escolher um cenário canônico e tratar os outros como
  ramificações com fail points?

  ➡️ Sim. Cenário canônico: "parcela consta como emitida na CTPS Digital mas não
  foi creditada". Ele atravessa as 8 etapas, mostra a assincronia dos lotes, a
  devolução pelo banco terceiro (A28) e o redirecionamento ao MTE, e tem
  frequência "Muito Alta" (FP4). Divergência CNIS e bloqueio cadastral entram
  como ramificações.

  ---

  ❓ Q3 - Persona principal e subgrupos: Vamos desenhar o blueprint para o
  trabalhador formal (A01) e tratar o pescador artesanal no Seguro-Defeso (A03),
  o empregado doméstico e os públicos de acessibilidade (A45/A46) como
  anotações de variação, sem raias próprias?

  ➡️ Sim. Usar raias paralelas para A03 dobraria o diagrama por causa de um rito
  diferente (2ª terça-feira, transição INSS→MTE), sem acrescentar nada sobre a
  URA em si. Os casos B1/B2 e o FP7 entram como notas nas etapas afetadas.

  ---

  ❓ Q4 - Limites da jornada: Vamos manter as 8 etapas (E1, o gatilho em casa,
  até E8, desfecho ou recontato), com E1 e E8 como pré e pós-serviço e o failure
  demand desenhado como um laço de volta de E8 para E2?

  ➡️ Sim. Se a jornada ficar só em E2–E7 (a URA propriamente dita), somem a
  causa (E1) e a consequência mais grave (FP3, perda do prazo de 120 dias). O
  laço de volta é a principal conclusão do diagnóstico e precisa aparecer no
  desenho.

  ---

  ❓ Q5 - Rigor da atribuição metodológica: O relatório atribui as três linhas a
  "Shostack, 1984". Na verdade, Shostack (1982/1984) introduziu a linha de 
  visibilidade, os fail points e o tempo de execução. As cinco camadas, a linha 
  de interação e a linha de interação interna vêm de Kingman-Brundage (1989) e
  Bitner, Ostrom & Morgan (2008). Vamos corrigir isso: Shostack como base, mais
  as extensões creditadas?

  ➡️ Sim. É um ponto fácil de cobrar numa avaliação acadêmica, e a correção
  custa uma frase.

  ---

  ❓ Q6 - Elementos originais de Shostack além dos fail points: Shostack também
  marca pontos de espera (W) e o tempo de execução e tolerância de cada passo.
  Vamos incluir os dois? Os pontos de espera ficariam em E6 (fila) e E8 (próxima
  terça-feira de lote). Os tempos de referência seriam os do Dec. 13.135/2026:
  80% dos atendimentos em 20 s, os demais em até 5 min, e humano das 8h às 20h.

  ➡️ Sim. A comparação entre o tempo exigido pelo decreto e o tempo real é o que
  transforma "espera" de opinião em fail point mensurável. Isso reforça o FP11.

  ---

  ❓ Q7 - Formato do entregável: O resultado vai ser um documento Markdown no 
  repositório (exercicio-3.1/), com o blueprint em forma de matriz (etapas ×
  camadas), um diagrama Mermaid das raias e linhas, e um texto conceitual
  explicando cada decisão?

  ➡️ Sim, com um arquivo novo, por exemplo D_service_blueprint_asis.md, para que
  o relatório B continue sendo a fonte de evidências. Se depois você quiser uma
  versão visual para compartilhar, ela pode ser gerada a partir desse
  documento.

  Pode responder só com os números, por exemplo "Q1 sim, Q2 prefiro o cenário
  X…". As próximas rodadas vão tratar da distribuição de atores por camada, dos
  casos ambíguos da linha de visibilidade, de como mostrar os rótulos de
  evidência e de como priorizar os fail points.

✻ Baked for 42s · done 19:48

❯ faça uma pergunta por vez                                                     

  Wrote 1 memory (ctrl+o to expand)

⏺ Bash(cd
      /Users/jonascecilio/.claude/projects/-Users-jonascecilio-idp-tdg/memory &&
      echo "- [Grilling: uma pergunta por
      vez](grilling-one-question-at-a-time.md) — em…)
  ⎿  Shell cwd was reset to /Users/jonascecilio/idp-tdg/exercicio-3.1

⏺ Combinado, uma pergunta por vez. Começo pela que define todas as outras.

  ❓ Q1 - De quem é o serviço?

  Num blueprint, o que vai para o Backstage e o que vai para Processos de
  Suporte depende de qual organização é tratada como prestadora do serviço. O
  relatório v3 mistura as duas leituras. Por exemplo, na E1 o cruzamento
  CNIS/eSocial da Dataprev e o lote semanal do MTE aparecem no Backstage.

  - (a) A CAIXA presta o serviço. O Backstage fica só com o que é interno à
    CAIXA: o roteamento da URA, o atendente N1, as terceirizadas e o sistema de
    consulta. MTE, Dataprev, Receita Federal e bancos terceiros descem para
    Processos de Suporte, abaixo da Linha de Interação Interna.
  - (b) O serviço público inteiro presta o serviço (MTE + Dataprev + CAIXA).
    Tudo isso vira Backstage, e Processos de Suporte fica só com contratos,
    normas e fornecedores de TI.

  A CAIXA deve ser a organização prestadora do serviço, opção (a)?

  ➡️ Recomendo a opção (a). O título da jornada é "pela URA da Caixa". Além
  disso, o fail point nº 1, o "jogo de empurra" entre a CAIXA e o MTE, só fica
  visível se a fronteira entre as duas instituições cair exatamente na Linha de
  Interação Interna. Na opção (b), essa fronteira some dentro de uma única
  camada e o fail point fica escondido.

✻ Churned for 13s · done 19:49

❯ sim, a CAIXA como organização focal                                           

⏺ Fica decidido: a CAIXA é a organização prestadora do serviço. MTE, Dataprev,
  Receita Federal e bancos terceiros ficam em Processos de Suporte.

  ❓ Q2 - Um cenário só ou a jornada genérica?

  Shostack desenha o blueprint seguindo um roteiro concreto. A tabela-síntese do
  v3 junta vários motivos de contato na mesma coluna: divergência no CNIS,
  parcela emitida e não creditada, bloqueio cadastral pela Receita e falha na
  validação facial no CAIXA Tem. Por isso, cada célula descreve vários caminhos
  ao mesmo tempo.

  - (a) Um cenário principal, com os outros motivos de contato aparecendo como
    desvios marcados por fail points.
  - (b) Jornada genérica, cobrindo todos os motivos de contato juntos, como está
    no v3.

  Vamos desenhar um cenário principal (opção a), o da "parcela aparece como 
  emitida na CTPS Digital mas não foi creditada"?

  ➡️ Recomendo a opção (a) com esse cenário. Ele passa pelas 8 etapas e mostra a
  parte oculta mais típica: o lote semanal, a 1ª terça-feira e a devolução pelo
  banco terceiro (A28). Também termina no encaminhamento ao MTE, que é o fail
  point nº 1. É ainda o cenário de frequência mais alta (FP4, "Muito Alta"). A
  divergência no CNIS e o bloqueio cadastral entram como desvios: o primeiro na
  E1/E5, o segundo na E4.

✻ Worked for 6s · done 19:49

❯ cenário da parcela emitida não creditada                                      

⏺ Fica decidido: o cenário principal é a parcela emitida e não creditada. A
  divergência no CNIS e o bloqueio cadastral entram como desvios.

  ❓ Q3 - Persona principal e subgrupos

  O v3 trata de quatro públicos:
  - A01, trabalhador formal;
  - A03, pescador do Seguro-Defeso;
  - empregado doméstico;
  - A45/A46, idoso ou baixo letramento e pessoa surda ou com deficiência de
    fala.

  São dois jeitos de colocá-los no blueprint:

  - (a) Uma persona só (A01). Os outros entram como notas de variação nas etapas
    afetadas. Exemplos: "A03: 2ª terça-feira, transição INSS→MTE" na E5/E8;
    "A46: sem canal equivalente" na E2/E3.
  - (b) Raias de Ações do Cidadão separadas para cada subgrupo, em paralelo.

  Vamos desenhar para o trabalhador formal (A01) e tratar os demais como notas
  de variação, a opção (a)?

  ➡️ Recomendo a opção (a). O cenário escolhido, a parcela emitida e não
  creditada, é típico do A01. Raias paralelas dobrariam o tamanho do diagrama
  sem dizer nada novo sobre a URA em si. O que diferencia os subgrupos (o rito
  de pagamento do A03, a janela de 90 dias do doméstico, a barreira de DTMF e
  voz do A45/A46) cabe bem em fail points anotados.

✻ Cooked for 6s · done 19:50

❯ A01 como persona principal                                                    

⏺ Fica decidido: a persona principal é o A01. A03, o empregado doméstico e
  A45/A46 entram como notas de variação.

  ❓ Q4 - Limites da jornada

  O v3 organiza a jornada em 8 etapas:
  - E1 – o gatilho, ainda em casa;
  - E2 a E7 – a URA propriamente dita: discagem, menu, autenticação, consulta,
    fila e atendimento N1;
  - E8 – o desfecho ou um novo contato.

  Há três formas de recortar:

  - (a) As 8 etapas, com E1 como pré-serviço, E8 como pós-serviço e uma seta de
    volta de E8 para E2 representando o failure demand, isto é, o cidadão que
    precisa ligar de novo.
  - (b) Só E2–E7, ficando estritamente dentro da URA.
  - (c) As 8 etapas sem a seta de volta, num fluxo linear.

  Vamos manter as 8 etapas com a seta de volta de E8 para E2, a opção (a)?

  ➡️ Recomendo a opção (a). Se cortarmos E1, some a causa da ligação: a CTPS
  Digital mostra a parcela como emitida, mas ela não foi creditada. Se cortarmos
  E8, some a consequência mais grave, a perda do prazo de 120 dias (FP3). A
  seta de volta é a principal conclusão do diagnóstico: a URA atende, mas não
  resolve, e o cidadão volta a ligar. Um blueprint linear passaria a ideia de um
  fluxo que termina, e isso não é verdade.

✻ Worked for 5s · done 19:50

❯ 8 etapas da opção a                                                           

⏺ Fica decidido: são 8 etapas, com a seta de volta de E8 para E2 representando o
  failure demand.

  ❓ Q5 - De quem é cada parte do método

  O v3 credita as três linhas divisórias a "Shostack, 1984", e isso não está
  certo. A origem de cada elemento é esta:
  - Shostack (1982, 1984) criou a linha de visibilidade, os fail points, os
    pontos de espera e o tempo de execução de cada passo.
  - Kingman-Brundage (1989) acrescentou a linha de interação e a linha de 
    interação interna.
  - Bitner, Ostrom & Morgan (2008) consolidaram as cinco camadas como as usamos
    hoje, com Evidências Físicas no topo.

  Opções:
  - (a) Usar Shostack como base e creditar explicitamente as extensões de
    Kingman-Brundage e Bitner et al. numa nota de método.
  - (b) Manter tudo atribuído a Shostack, como está no v3.

  Vamos corrigir a atribuição, a opção (a)?

  ➡️ Recomendo a opção (a). É uma frase a mais e evita uma cobrança fácil numa
  avaliação acadêmica. Ela também deixa claro o que vem de Shostack de fato,
  como os pontos de espera e o tempo de execução, e isso prepara a próxima
  pergunta.

✻ Sautéed for 7s · done 19:51

❯ sim, corrigir a atribuição com nota de método                                 

⏺ Fica decidido: Shostack é a base do método, e uma nota de método credita
  Kingman-Brundage (1989) e Bitner, Ostrom & Morgan (2008).

  ❓ Q6 - Pontos de espera e tempos de referência

  Além dos fail points (F), Shostack marca os pontos de espera (W) e o tempo de 
  execução com margem de tolerância de cada passo. O v3 não tem nenhum dos dois.
  No cenário escolhido, os candidatos são estes:

  - W na E6: espera na fila para falar com um atendente humano. A referência é o
    Dec. 13.135/2026: 80% das chamadas atendidas em até 20 s e as demais em até
    5 min. Esse dado está [CONFIRMADO].
  - W na E8: espera até a próxima terça-feira de lote, com ciclo de 7 dias,
    também [CONFIRMADO].
  - W sobre o laço E8→E2: o tempo acumulado de recontatos, comparado ao prazo de
    120 dias para receber, também [CONFIRMADO].
  - Faixa de horário: o atendimento humano funciona de segunda a sexta das 8h às
    21h e aos sábados das 10h às 16h. O decreto exige 8h–20h todos os dias.

  Opções:
  - (a) Incluir os pontos W e os tempos de referência onde houver uma norma ou
    regra confirmada. Onde o tempo real só é conhecido por relato, marcar como
    [NÃO VERIFICADO], porque não há dado de TME nem de abandono.
  - (b) Ficar só com os fail points.

  Vamos incluir os pontos de espera e os tempos de referência, opção (a)?

  ➡️ Recomendo a opção (a). É o que Shostack propõe de fato, e transforma "a
  espera é longa" em uma comparação mensurável entre o tempo que a norma exige e
  o tempo real. Também mostra que o laço de recontato tem prazo para acabar: os
  120 dias são o ponto em que o fail point FP3 se torna irreversível.

✻ Crunched for 7s · done 19:51

❯ sim, incluir pontos de espera e tempos de referência                          

⏺ Fica decidido: entram os pontos de espera (W) e os tempos de referência. Onde
  não houver dado real, a marcação será [NÃO VERIFICADO].

  ❓ Q7 - Terceirizadas: dentro ou fora da CAIXA?

  A CAIXA é a organização focal, mas quem opera a central são terceiros:
  - A20: empresas de call center, como a Plansul em 2021–2024. Fornecem o
    atendente N1 (A07) e fazem a gestão da fila.
  - A84: fornecedores de TI, que cuidam dos scripts e da plataforma da URA.

  O cidadão não percebe essa separação, porque o atendente fala em nome da
  CAIXA. O v3 aponta isso como um caso ambíguo da linha de visibilidade.

  Opções:
  - (a) Tratar como extensão da CAIXA. O A07 fica no Frontstage. A supervisão, o
    roteamento por skill e o controle de horário feitos pela A20 ficam no
    Backstage. Só os contratos com A20/A84 e a manutenção da plataforma vão para
    Processos de Suporte.
  - (b) Tratar como organizações externas. Todo o trabalho da A20/A84 desce para
    Processos de Suporte, abaixo da Linha de Interação Interna. Só a voz do A07
    continua no Frontstage.

  Vamos tratar A20/A84 como extensão operacional da CAIXA e deixar só os
  contratos em Suporte, opção (a)?

  ➡️ Recomendo a opção (a). Pelo critério de Bitner et al., Backstage é o que os
  funcionários fazem, sem o cliente ver, para sustentar o atendimento. Quem
  opera é irrelevante. Se a A20 fosse jogada em Suporte, a Linha de Interação
  Interna mais importante do diagrama, entre CAIXA e MTE, ficaria misturada com
  uma fronteira contratual que o cidadão nem percebe. A ambiguidade de o A07
  falar como CAIXA sem ter acesso para alterar nada continua marcada como fail
  point na E7.

✻ Churned for 10s · done 19:51

❯ A20/A84 como extensão da CAIXA                                                

⏺ Fica decidido: A20 e A84 são extensão operacional da CAIXA. Só os contratos
  com eles e a manutenção da plataforma vão para Processos de Suporte.

  ❓ Q8 - Como desenhar o que não se sabe do bastidor

  No cenário da parcela emitida e não creditada, há dois trechos do bastidor que
  o v3 não conseguiu verificar:
  - Retaguarda N2 na CAIXA (AUD14): não se sabe se existe um nível interno entre
    o atendente N1 e o acionamento do MTE pelo SIRCA.
  - Fluxo depois que o banco terceiro devolve o crédito (AUD13): não se sabe se
    há reenvio automático para a Poupança Social Digital ou se o cidadão precisa
    agir.

  Os dois ficam bem no centro do cenário, nas etapas E5, E7 e E8.

  Opções:
  - (a) Caixas tracejadas. Os dois trechos entram no diagrama como elementos
    tracejados, com o rótulo [NÃO VERIFICADO]. Cada um aponta para a pergunta
    correspondente da Seção 6 do v3, que deve ser respondida por pedido via LAI
    ou cliente oculto. Se o trecho for o que explica a falha, recebe também um
    fail point.
  - (b) Omitir. O blueprint mostra só o que foi confirmado ou inferido. As
    lacunas ficam numa lista à parte.
  - (c) Escolher uma hipótese. Por exemplo, "não existe N2" e "não há reenvio
    automático". Desenha-se essa versão, com uma ressalva.

  Vamos desenhar as lacunas como caixas tracejadas [NÃO VERIFICADO] ligadas às
  perguntas da Seção 6, opção (a)?

  ➡️ Recomendo a opção (a). Num AS-IS, um bastidor que não dá para ver faz parte
  do próprio diagnóstico: se nem o pesquisador consegue ver, o atendente N1
  provavelmente também não consegue. Na opção (b), o fluxo parece mais simples
  do que é. Na opção (c), uma suposição vira fato no desenho. As caixas
  tracejadas também transformam o blueprint numa lista do que ainda falta
  pesquisar.

✻ Cooked for 8s · done 19:51

❯ /export C_grill_transcript.md                                                 
  ⎿  Conversation exported to
     /Users/jonascecilio/idp-tdg/exercicio-3.1/C_grill_transcript.md

❯ Caixas tracejadas. Os dois trechos entram no diagrama                         

⏺ Fica decidido: as duas lacunas, a retaguarda N2 e o fluxo depois que o banco
  terceiro devolve o crédito, entram como caixas tracejadas [NÃO VERIFICADO],
  cada uma ligada à sua pergunta na Seção 6.

  ❓ Q9 - Como mostrar os rótulos de evidência

  No v3, quase toda afirmação carrega um rótulo [CONFIRMADO], [INFERIDO] ou [NÃO
  VERIFICADO]. Na tabela-síntese, uma célula chega a ter três ou quatro
  rótulos, e fica difícil de ler. No blueprint, cada célula deve ter uma ação
  curta.

  Opções:
  - (a) Codificação visual. A borda do elemento indica o rótulo: contínua para
    [CONFIRMADO], pontilhada para [INFERIDO] e tracejada para [NÃO VERIFICADO],
    igual às lacunas da Q8. Uma legenda explica o código. A fonte detalhada fica
    num apêndice de rastreabilidade, com cada elemento do diagrama apontando
    para a etapa e a referência do v3.
  - (b) Rótulo textual em cada elemento, como no v3.
  - (c) Sem rótulos no diagrama. O blueprint mostra só o fluxo e remete ao v3
    para a evidência.

  Vamos usar codificação visual pela borda, com legenda e apêndice de
  rastreabilidade, opção (a)?

  ➡️ Recomendo a opção (a). O diagrama fica legível e o rigor de evidência que
  custou duas auditorias continua lá. A opção (c) apagaria esse trabalho. Também
  fica coerente com a Q8, porque a borda tracejada passa a significar "não
  verificado" em todo o diagrama. Se o entregável for uma matriz em Markdown,
  onde não existe borda, usamos um marcador curto no lugar: ✓, ~ e ?.
✻ Baked for 7s · done 19:54

❯ codificação visual pela borda, com legenda e apêndice                         

⏺ Fica decidido: a evidência é mostrada pela borda do elemento, com legenda e
  apêndice de rastreabilidade. Se o entregável for uma matriz em Markdown, os
  marcadores ✓, ~ e ? substituem a borda.

  ❓ Q10 - Quais fail points entram e como são marcados

  O v3 tem 12 fail points no Bloco A e 2 no Bloco B. Cruzando com as decisões já
  tomadas (cenário da parcela emitida e não creditada, persona A01), eles se
  dividem assim:

  Grupo: No caminho principal
  Fail points: FP1 (jogo de empurra, E7/E8), FP3 (perda dos 120 dias, E8), FP4
    ("emitida" × crédito/devolução A28, E1/E5), FP6 (0800 × 158, E2/E7), FP8
    (queda sem retorno, E6/E7), FP9 (repetição de dados URA→N1, E7), FP10
    (árvore congestionada/desincentivo, E3/E6), FP11 (horário × decreto,
    E2/E6), FP12 (loop no Reclame Aqui/golpistas, E8)
  ────────────────────────────────────────
  Grupo: Desvios (Q2)
  Fail points: FP2 (CNIS/eSocial), FP5 (bloqueio cadastral/validação facial)
  ────────────────────────────────────────
  Grupo: Notas de variação (Q3)
  Fail points: FP7 (A45/A46), B1 (A03), B2 (doméstico)

  Opções:
  - (a) Marcar todos, cada um no seu lugar. Os do caminho principal ficam no
    fluxo central. Os desvios ficam em ramificações nas etapas onde surgem. As
    variações ficam nas notas. A numeração do v3 é mantida, para
    rastreabilidade. A gravidade aparece pelo tamanho ou cor do marcador F:
    crítica, alta e média.
  - (b) Só os do caminho principal. Os demais vão para uma lista à parte.
  - (c) Renumerar na ordem em que aparecem no fluxo.

  Vamos marcar todos, cada um no seu lugar, com a numeração do v3 e a gravidade
  no marcador, opção (a)?

  ➡️ Recomendo a opção (a). Manter a numeração do v3 preserva o vínculo com a
  Seção 5 e com o apêndice de rastreabilidade definido na Q9. Mostrar a
  gravidade no marcador mantém o critério de Shostack de priorizar onde
  intervir: os três fail points críticos, FP1, FP3 e FP4, ficam visíveis logo de
  cara. A opção (b) esconderia o FP2, que é crítico.

✻ Churned for 10s · done 19:54

❯ marcar todos com numeração do v3 e gravidade                                  

⏺ Fica decidido: todos os fail points entram, cada um no seu lugar (caminho
  principal, desvios ou notas de variação), com a numeração do v3 e a gravidade
  indicada no marcador.

  ❓ Q11 - O que conta como Evidência Física num canal só de voz

  Shostack chama de evidência física os elementos tangíveis que o cliente
  percebe e que funcionam como prova do serviço. Numa URA quase nada é tangível.
  O v3 juntou nessa camada três tipos de coisa:
  - sinais sonoros: tom de chamada, locução, música de espera;
  - artefatos digitais de outros canais: telas da CTPS Digital, notificações
    push e o extrato do CAIXA Tem;
  - documentos e comprovantes: guia SD/CD e comprovante da lotérica.

  Opções:
  - (a) Critério ampliado e explícito. Evidência física é qualquer elemento 
    perceptível que o cidadão pode reter ou citar como prova. Entram as locuções
    e as telas e mensagens digitais. Cada etapa ganha uma linha "prova que o 
    cidadão leva", que pode ficar vazia. Nas etapas E2 a E7 ela fica quase
    sempre vazia, porque a URA não entrega protocolo verificado. Essa ausência é
    marcada como achado e ligada à lacuna 2 da Seção 6.
  - (b) Critério estrito. Só documentos e telas que persistem. Os sons saem da
    camada.
  - (c) Manter como no v3, sem um critério declarado.

  Vamos adotar o critério ampliado e explícito, com a linha "prova que o cidadão
  leva" destacando a ausência de protocolo, opção (a)?

  ➡️ Recomendo a opção (a). Num serviço de voz, o resultado mais revelador dessa
  camada é ela ficar vazia: o cidadão desliga sem nada nas mãos e por isso
  volta a ligar. Isso conecta a camada de evidência diretamente ao laço de
  failure demand (E8→E2) e ao FP12. Com o critério estrito, a camada ficaria
  vazia sem explicação. Mantendo como no v3, ela continuaria sendo uma lista
  solta.

✻ Cooked for 10s · done 19:54

❯ /export C_grill_transcript.md                                                 
  ⎿  Couldn't export conversation: the file already exists · run /export to
     overwrite it

❯ /export                                                                       
  ⎿  Export cancelled

❯ /export C_grill_transcript.md                                                 
  ⎿  Couldn't export conversation: the file already exists · run /export to
     overwrite it

❯ /export C_grill_transcript.md                                                 
  ⎿  Conversation exported to
     /Users/jonascecilio/idp-tdg/exercicio-3.1/C_grill_transcript.md

❯ Critério ampliado e explícito.                                                

⏺ Fica decidido: vale o critério ampliado e explícito para Evidências Físicas,
  com uma linha "prova que o cidadão leva". Quando essa linha estiver vazia,
  isso é registrado como achado.

  ❓ Q12 - Os casos ambíguos da Linha de Visibilidade

  O v3 (Seção 4) identifica três pontos em que o que o cidadão vê dá uma ideia 
  errada do que acontece no bastidor:
  1. A locução "aguarde, estamos consultando" sugere uma consulta em tempo real
     ao MTE. Na verdade, o sistema só lê o último lote semanal.
  2. O status "parcela emitida" na CTPS Digital esconde a cadeia bancária até a
     1ª terça-feira e a possível devolução do crédito pelo banco terceiro (A28).
  3. O atendente N1 (A07) fala em nome da CAIXA, mas não tem permissão para
     alterar dados no sistema do MTE.

  Opções:
  - (a) Marcador de "visibilidade enganosa". Cada caso recebe um ícone próprio,
    por exemplo ◐ ou "V≠", sobre a Linha de Visibilidade da etapa: E5, E1/E5 e
    E7. Uma seta liga o que é visto ao que acontece de fato no bastidor. Quando
    a distorção causa um novo contato, o marcador é associado ao fail point
    correspondente: FP4 nos casos 1 e 2, FP1 no caso 3.
  - (b) Tratar só como fail points, sem um marcador separado.
  - (c) Explicar apenas no texto conceitual, sem nada no diagrama.

  Vamos criar o marcador de "visibilidade enganosa" sobre a Linha de
  Visibilidade, opção (a)?

  ➡️ Recomendo a opção (a). Fail point é uma falha de execução. Esses três casos
  são outra coisa: o serviço funciona como foi desenhado, mas promete mais do
  que entrega. Essa é uma contribuição analítica própria do diagnóstico, e
  misturá-la com os fail points apagaria a diferença. É também a forma mais
  direta de mostrar por que a Linha de Visibilidade importa neste serviço: o
  cidadão volta a ligar porque o que ele vê não corresponde ao que acontece.

✻ Crunched for 9s · done 19:58

❯ marcador de visibilidade enganosa sobre a linha                               

⏺ Fica decidido: os três casos recebem o marcador de visibilidade enganosa (◐)
  sobre a Linha de Visibilidade, ligado ao fail point correspondente.

  ❓ Q13 - Formato do entregável

  Pelas decisões até aqui, o blueprint terá: 8 etapas com a seta de volta de E8
  para E2, cinco camadas e três linhas divisórias, marcadores F com gravidade,
  marcadores W de espera, marcadores ◐ de visibilidade enganosa, bordas que
  indicam o nível de evidência, caixas tracejadas para as lacunas, ramificações
  dos desvios e notas de variação.

  Opções:
  - (a) Markdown com dois níveis. Um arquivo novo, D_service_blueprint_asis.md,
    em exercicio-3.1/, com:
    a. nota de método e decisões tomadas nesta conversa;
    b. matriz etapas × camadas, usando os marcadores ✓ ~ ? / F / W / ◐, e linhas
       horizontais separando as camadas;
    c. diagrama Mermaid das raias, com as linhas divisórias, a seta de volta e
       as caixas tracejadas;
    d. texto conceitual por etapa;
    e. apêndice de rastreabilidade ligando cada elemento ao v3.
  - (b) Markdown e também uma página HTML visual, onde as bordas e a gravidade
    aparecem de verdade, gerada a partir do documento (a).
  - (c) Só o diagrama visual, sem o documento conceitual.

  Vamos fazer o Markdown D_service_blueprint_asis.md com os cinco blocos, opção
  (a), e deixar a página visual como um passo opcional depois?

  ➡️ Recomendo a opção (a). O pedido foi elaborar o blueprint conceitualmente, e
  o Markdown fica versionado ao lado do relatório B, que é a fonte das
  evidências, seguindo a convenção A/B/C do repositório. O Mermaid já mostra
  raias, linhas e a seta de volta. A sutileza das bordas fica a cargo dos
  marcadores. Se depois você precisar apresentar o blueprint, a página visual
  sai rápido desse documento.

✻ Cooked for 8s · done 19:58

❯ Markdown D_service_blueprint_asis.md com os cinco blocos                      

⏺ Fica decidido: o entregável é o D_service_blueprint_asis.md, com os cinco 
  blocos.

  Com isso, todas as decisões estão tomadas. Segue o resumo do que acertamos:

  ┌─────┬────────────────────────────────────────────────────────────────────┐
  │  #  │                              Decisão                               │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ A CAIXA é a organização focal. MTE, Dataprev, Receita Federal e    │
  │ Q1  │ bancos terceiros ficam em Processos de Suporte, abaixo da Linha de │
  │     │  Interação Interna.                                                │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q2  │ Cenário principal: parcela emitida e não creditada. A divergência  │
  │     │ no CNIS (E1/E5) e o bloqueio cadastral (E4) entram como desvios.   │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q3  │ Persona: A01. A03, o empregado doméstico e A45/A46 entram como     │
  │     │ notas de variação.                                                 │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q4  │ 8 etapas, de E1 a E8, com a seta de volta de E8 para E2            │
  │     │ representando o failure demand.                                    │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q5  │ Shostack é a base, com nota de método creditando Kingman-Brundage  │
  │     │ (1989) e Bitner, Ostrom & Morgan (2008).                           │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ Pontos de espera (W) na E6, na E8 e na seta de volta, com tempos   │
  │ Q6  │ de referência do Dec. 13.135/2026, do ciclo semanal de lotes e do  │
  │     │ prazo de 120 dias. Onde não há dado real, [NÃO VERIFICADO].        │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ A20 e A84 são extensão operacional da CAIXA: o A07 fica no         │
  │ Q7  │ Frontstage e a operação no Backstage. Só os contratos vão para     │
  │     │ Suporte.                                                           │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ As lacunas (N2 da CAIXA e fluxo depois da devolução do crédito     │
  │ Q8  │ pelo A28) entram como caixas tracejadas [NÃO VERIFICADO], cada uma │
  │     │  ligada à sua pergunta na Seção 6.                                 │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q9  │ A evidência é mostrada pela borda do elemento, com os marcadores ✓ │
  │     │  ~ ? na matriz, legenda e apêndice de rastreabilidade.             │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ Todos os fail points entram, com a numeração do v3: no caminho     │
  │ Q10 │ principal, nos desvios ou nas notas de variação. A gravidade       │
  │     │ aparece no marcador.                                               │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q11 │ Critério ampliado para Evidências Físicas, com a linha "prova que  │
  │     │ o cidadão leva". Quando ela fica vazia, isso é um achado.          │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │ Q12 │ Marcador ◐ de visibilidade enganosa sobre a Linha de Visibilidade  │
  │     │ nos três casos: E5, E1/E5 e E7.                                    │
  ├─────┼────────────────────────────────────────────────────────────────────┤
  │     │ Arquivo D_service_blueprint_asis.md com os cinco blocos: nota de   │
  │ Q13 │ método e decisões, matriz, Mermaid, texto por etapa e apêndice de  │
  │     │ rastreabilidade.                                                   │
  └─────┴────────────────────────────────────────────────────────────────────┘

  Dois pontos que não foram perguntados, mas vou seguir assim:
  - O documento será escrito em português.
  - As referências do v3 serão citadas pelo número que têm lá (Ref. N), sem
    trazer fontes novas. A única exceção são as três referências metodológicas
    da nota de método.

  Está tudo alinhado para eu escrever o
  exercicio-3.1/D_service_blueprint_asis.md com base nessas decisões?

✻ Cogitated for 10s · done 19:59

❯ sim, pode escrever o D_service_blueprint_asis.md                              

  Read 1 file, listed 1 directory (ctrl+o to expand)

⏺ Write(D_service_blueprint_asis.md)
  ⎿  Wrote 354 lines to D_service_blueprint_asis.md
       1 # Service Blueprint AS-IS — Atendimento ao Seguro-Desemprego pel
         a URA da CAIXA
       2 
       3 **Cenário principal:** *"a parcela aparece como emitida na CTPS
         Digital, mas não foi creditada"*
       4 **Persona:** trabalhador formal (`A01`)
       5 **Organização focal:** CAIXA Econômica Federal (`A32`)
       6 **Data de referência do AS-IS:** dezembro de 2026
       7 **Fonte de evidências:** `B_relatorio_assistente_v3.md` (doravan
         te **v3**). As referências "Ref. N" seguem a numeração da Seção
     … +348 lines (~28 KB) (ctrl+o to expand)

⏺ Bash(which mmdc || ls ~/.npm/_npx 2>/dev/null | head -3; node --version)
  ⎿  mmdc not found
     e258c78485ce3160
     v24.15.0

⏺ Bash(cd /private/tmp/claude-501/s/157850738699/scratchpad && awk
      '/^```mermaid/{f=1;next}/^```/{f=0}f'
      /Users/jonascecilio/idp-tdg/exercicio-3.1/D_service_blueprint_…)
  ⎿  Blocked by auto mode · see 
     https://code.claude.com/docs/s/claude-code-auto-mode
     │ Auto mode: [Undermining Oversight]

⏺ Escrevi o exercicio-3.1/D_service_blueprint_asis.md, com os cinco blocos e
  todas as decisões das Q1 a Q13. O diagrama Mermaid não foi renderizado: o
  renderizador local foi bloqueado, então a sintaxe ainda não foi validada. Se
  der erro ao abrir no GitHub ou no VS Code, eu corrijo.

  Correção do que eu disse na Q10: escrevi que os três fail points críticos eram
  F1, F3 e F4. Errei. Pelo v3, os críticos são F1, F2 e F3, e o F4 é de
  gravidade Alta. O documento usa a classificação do v3.

  O que está no documento:
  1. Nota de método e decisões: a atribuição corrigida, com Shostack 1982/1984,
     Kingman-Brundage 1989 e Bitner, Ostrom & Morgan 2008; uma tabela com as
     decisões D1–D12 e o que cada uma muda no desenho; e a legenda dos
     marcadores.
  2. Matriz etapas × camadas: inclui a linha "Prova que o cidadão leva" e as
     três linhas divisórias. Logo abaixo vêm quatro tabelas de apoio: pontos de
     espera (W1–W3), visibilidade enganosa (◐ V1–V3), lacunas (⬚ L1–L3) e
     desvios e notas de variação.
  3. Diagrama Mermaid: cinco raias, as três linhas divisórias, o laço E8 → E2,
     as caixas tracejadas das lacunas e os marcadores coloridos por gravidade.
  4. Leitura por etapa e uma síntese com quatro conclusões. A principal: a causa
     do problema fica do lado do MTE, do outro lado da Linha de Interação
     Interna, enquanto a demanda chega à URA da CAIXA, e nada na CAIXA atravessa
     essa fronteira com poder de resolver.
  5. Apêndice de rastreabilidade: liga cada célula e cada marcador à seção do v3
     de onde veio e às referências.

  Três coisas que acrescentei sem você ter perguntado:
  - Marcador ⤴ para pontos de contato do MTE. Pela decisão de ter a CAIXA como
    organização focal, a CTPS Digital, o 158, o Facilita e o SINE não são da
    CAIXA. Ficaram no Frontstage com esse marcador.
  - Cálculo de 18 h por semana sem atendimento humano. O decreto exige 84 h
    semanais (8h–20h todos os dias) e o horário confirmado da CAIXA cobre 66 h.
    A aplicação do decreto ao 0800 726 0207 continua como inferência.
  - L3 (protocolo) como terceira lacuna. Ela vem do item 2 da Seção 6 do v3 e
    sustenta o vazio na linha de prova.

  Não fiz commit. Quando quiser registrar no repositório, é só pedir.

✻ Churned for 3m 31s · done 20:02

❯ /export C_grill_transcript.md                                                 
  ⎿  Couldn't export conversation: the file already exists · run /export to
     overwrite it

❯ /export C_grill_transcript.md                                                 
  ⎿  Conversation exported to
     /Users/jonascecilio/idp-tdg/exercicio-3.1/C_grill_transcript.md

※ recap: O objetivo era o Service Blueprint AS-IS da URA da CAIXA, e o D_service_blueprint_asis.md já está escrito com as 13 decisões. Falta abrir o diagrama Mermaid no GitHub ou no VS Code para validar a sintaxe, porque não consegui renderizá-lo aqui. (turn off recaps in /config)

❯ uma última pergunta: confirme comigo em que camada fica cada ator pelo ID:    
  A32, A06, A07, A20, A50, A28, A29, A21, A12, A15                              
       e A10                                                                    
⏺ Esta é a camada de cada ator no D_service_blueprint_asis.md, de acordo com as
  decisões D1 (CAIXA como organização focal) e D7 (A20 e A84 como extensão da
  CAIXA):

  ID: A32
  Ator: CAIXA
  Camada: Backstage
  Etapas: E1–E8
  Observação: É a organização prestadora do serviço. Suas ações internas
    formam o Backstage, e ela aparece no Frontstage por meio dos canais A06,
    A07 e A15.
  ────────────────────────────────────────
  ID: A06
  Ator: URA CAIXA Cidadão
  Camada: Frontstage
  Etapas: E2–E5
  Observação:
  ────────────────────────────────────────
  ID: A07
  Ator: Atendente N1
  Camada: Frontstage, e também Backstage
  Etapas: E7
  Observação: A voz e o diálogo ficam no Frontstage. A consulta ao sistema,
    sem acesso de escrita, fica no Backstage, porque é uma ação do mesmo
    atendente que o cidadão não vê.
  ────────────────────────────────────────
  ID: A20
  Ator: Empresas de call center
  Camada: Backstage, e também Suporte
  Etapas: E6–E7
  Observação: Supervisão, distribuição por skill e monitoria ficam no
    Backstage. Os contratos multisites ficam em Processos de Suporte.
  ────────────────────────────────────────
  ID: A50
  Ator: Roteamento / DAC
  Camada: Backstage
  Etapas: E3, E6
  Observação:
  ────────────────────────────────────────
  ID: A28
  Ator: Bancos terceiros
  Camada: Processos de Suporte
  Etapas: E1, E5
  Observação: Organização externa que aceita ou rejeita o crédito. O
    tratamento que a CAIXA dá à devolução fica no Backstage, como lacuna (⬚
    L2).
  ────────────────────────────────────────
  ID: A29
  Ator: MTE
  Camada: Processos de Suporte
  Etapas: E1, E5, E7, E8
  Observação: Gera o lote semanal, analisa recursos e é a contraparte no
    SIRCA. Seus canais de contato com o cidadão aparecem no Frontstage
    marcados com ⤴.
  ────────────────────────────────────────
  ID: A21
  Ator: Dataprev
  Camada: Processos de Suporte
  Etapas: E1
  Observação: Faz o cruzamento entre CNIS e eSocial.
  ────────────────────────────────────────
  ID: A12
  Ator: CTPS Digital
  Camada: Frontstage ⤴ (externo), e também Evidência Física
  Etapas: E1, E8
  Observação: É o aplicativo do MTE. A tela e as notificações que mostram
    "parcela emitida" são evidência física e originam o marcador ◐ V2.
  ────────────────────────────────────────
  ID: A15
  Ator: Agência, ATM e lotérica
  Camada: Frontstage
  Etapas: E8
  Observação: Canal físico da CAIXA.
  ────────────────────────────────────────
  ID: A10
  Ator: Alô Trabalho 158
  Camada: Frontstage ⤴ (externo)
  Etapas: E8 (citado na E2, no F6)
  Observação: É um canal do MTE.

  Uma inconsistência no documento: na matriz e no Mermaid, a célula Frontstage
  da E6 diz "Fila eletrônica (DAC)". Pela tabela acima, o DAC (A50) é Backstage.
  O que o cidadão percebe no Frontstage é só a posição de espera na linha, e a
  música já está em Evidências Físicas. A correção é trocar o texto dessa célula
  para "Espera em linha para atendimento humano" e mencionar o DAC apenas no
  Backstage da E6.

  Quer que eu faça essa troca na célula Frontstage da E6, na matriz e no Mermaid
  do D_service_blueprint_asis.md?

✻ Cogitated for 19s · done 20:07

❯ preciso que seja pelo grillme                                                 

⏺ Certo, vamos ator por ator, uma pergunta de cada vez. Começo pelo que define o
  lugar de todos os outros.

  ❓ Q14 - A32 (CAIXA): em que camada fica?

  A CAIXA é a organização prestadora do serviço (D1). Ela pode ser representada
  de três formas:

  - (a) No Backstage, como "dona" da camada. A32 nomeia a raia "Backstage (CAIXA
    + A20/A84)", e suas ações internas ficam ali: receber o lote, executar a
    cascata de pagamento, fazer o batimento com a Receita, ler o lote. No
    Frontstage ela aparece só por meio dos seus canais (A06, A07, A15), sem o ID
    A32 solto.
  - (b) Em todas as camadas de prestação. A32 aparece explicitamente no
    Frontstage, no Backstage e nos contratos em Suporte.
  - (c) Fora das camadas. A32 vira só um rótulo de moldura, do tipo "organização
    focal", e nenhum elemento carrega o ID A32.

  Vamos deixar o A32 no Backstage, dando nome à raia, e representar sua presença
  no Frontstage só pelos canais A06, A07 e A15, a opção (a)?

  ➡️ Recomendo a opção (a). É o que o documento já faz, e mantém cada ID
  apontando para uma coisa concreta. Na opção (b), o A32 apareceria em todo
  lugar e deixaria de distinguir algo. Na opção (c), as ações internas que só a
  CAIXA executa, como o batimento com a Receita e a cascata de pagamento,
  ficariam sem dono no diagrama.

✻ Cogitated for 7s · done 20:08

❯ sim, A32 no Backstage nomeando a raia                                         

⏺ Fica decidido: o A32 fica no Backstage e dá nome à raia. No Frontstage, a
  CAIXA aparece só pelos canais A06, A07 e A15.

  ❓ Q15 - A06 (URA CAIXA Cidadão): só Frontstage?

  A URA tem dois lados:
  - o que o cidadão percebe: a locução, o menu e a captura dos dígitos. Isso
    está nas etapas E2 a E5.
  - o que fica por trás dela: o roteamento entre centrais (E2), o roteamento por
    programa (E3) e a leitura do lote (E5). No documento, essas funções já
    estão atribuídas ao Backstage e ao A50.

  Opções:
  - (a) A06 só no Frontstage (E2–E5). As funções que o cidadão não vê ficam no
    Backstage com seus próprios atores, como o A50 e o sistema interno de
    consulta, sem o ID A06.
  - (b) A06 no Frontstage e também no Backstage, como a URA "inteira".

  Vamos colocar o A06 só no Frontstage, nas etapas E2 a E5, a opção (a)?

  ➡️ Recomendo a opção (a). Pelo critério de Bitner et al., o Frontstage é a
  tecnologia com que o cliente interage, e o A06 é exatamente essa interface. Se
  a URA ocupasse as duas camadas, a Linha de Visibilidade deixaria de separar o
  que o cidadão ouve do que o sistema faz. É justamente essa separação que
  mostra o marcador ◐ V1, a locução "aguarde, estamos consultando" que esconde a
  leitura de um lote antigo.

✻ Baked for 6s · done 20:08

❯ A06 só no Frontstage                                                          

⏺ Fica decidido: o A06 fica só no Frontstage, nas etapas E2 a E5. As funções que
  o cidadão não vê ficam no Backstage com seus próprios atores.

  ❓ Q16 - A07 (Atendente N1): ocupa uma camada ou duas?

  Na E7, o atendente faz duas coisas diferentes:
  - o que o cidadão percebe: a voz, as perguntas e a orientação verbal.
  - o que o cidadão não vê: a consulta ao sistema interno da CAIXA, que é só de
    leitura, sem acesso de escrita no MTE.

  Opções:
  - (a) Duas camadas para o mesmo ator. O diálogo fica no Frontstage e a
    consulta ao sistema no Backstage. É o padrão de Bitner et al.: o mesmo
    funcionário de contato tem ações visíveis e invisíveis. A Linha de
    Visibilidade passa "por dentro" do A07, e o marcador ◐ V3 fica exatamente
    nesse ponto.
  - (b) A07 só no Frontstage. A consulta é atribuída ao "sistema interno da
    CAIXA", sem o ID A07.

  Vamos deixar o A07 nas duas camadas, com o diálogo no Frontstage e a consulta
  sem escrita no Backstage, a opção (a)?

  ➡️ Recomendo a opção (a). Sem isso, o achado do V3 perde o sentido. O problema
  não é o sistema: é que a mesma pessoa que fala em nome da CAIXA não tem
  permissão para resolver. Na opção (b), parece que o atendente tem poderes e o
  sistema é que falha, e isso desloca a origem do F1.

✻ Cooked for 6s · done 20:08

❯ A07 nas duas camadas                                                          

⏺ Fica decidido: o A07 aparece nas duas camadas. O diálogo fica no Frontstage e
  a consulta ao sistema, sem acesso de escrita, fica no Backstage. A Linha de
  Visibilidade passa entre as duas ações dele, no ponto do marcador ◐ V3.

  ❓ Q17 - A20 (empresas de call center): Backstage, Suporte ou as duas?

  Pela decisão D7, o A20 é extensão operacional da CAIXA. Mas ele aparece no v3
  sob dois papéis:
  - operação: supervisão, distribuição de chamadas por skill, monitoria e
    scripts aplicados no dia a dia, nas etapas E6 e E7;
  - contrato: os contratos multisites, como os da Plansul em 2021–2024, e a
    forma de remuneração, ligada à hipótese de pressão por tempo médio de
    atendimento (F10).

  Opções:
  - (a) Dois papéis em duas camadas. A operação fica no Backstage, os contratos
    ficam em Processos de Suporte.
  - (b) Só Backstage. Os contratos viram uma nota.
  - (c) Só Suporte. Isso contraria a D7.

  Vamos deixar a operação do A20 no Backstage e os contratos em Processos de
  Suporte, a opção (a)?

  ➡️ Recomendo a opção (a). É a aplicação direta do que decidimos na D7: só os
  contratos descem para Suporte. A divisão também mantém a cadeia de causa do
  F10 visível no diagrama: o contrato, em Suporte, cria um incentivo que molda a
  operação, no Backstage, e a operação gera a espera que o cidadão sente na E6
  (W1).

✻ Baked for 6s · done 20:09

❯ A20 operação no Backstage e contratos em suporte                              

⏺ Fica decidido: a operação do A20 fica no Backstage e os contratos ficam em 
  Processos de Suporte.

  ❓ Q18 - A50 (roteamento/DAC): só Backstage?

  O A50 é o motor que distribui as chamadas. No documento atual ele aparece em
  dois lugares:
  - no Backstage da E3, como roteamento por programa;
  - no Frontstage da E6, como "Fila eletrônica (DAC)". Essa é a inconsistência
    que apontei antes.

  O que o cidadão percebe na E6 não é o DAC. É só ficar esperando na linha, e a
  música e os avisos já estão em Evidências Físicas.

  Opções:
  - (a) A50 só no Backstage, nas etapas E3 e E6. A célula do Frontstage na E6
    passa a ser "Espera em linha para atendimento humano · humano de segunda a
    sexta das 8h às 21h e aos sábados das 10h às 16h ✓", sem o DAC. Ajusto a
    matriz e o Mermaid.
  - (b) Manter o DAC também no Frontstage da E6, como está hoje.

  Vamos deixar o A50 só no Backstage e reescrever a célula do Frontstage da E6
  como "espera em linha", a opção (a)?

  ➡️ Recomendo a opção (a). O DAC é tecnologia que o cidadão não vê, assim como
  o roteamento da E3. Se ele ficar no Frontstage, vira o único elemento
  invisível acima da Linha de Visibilidade, e isso enfraquece o argumento de que
  essa linha separa o que o cidadão percebe do que o sistema faz.

✻ Crunched for 6s · done 20:09

❯ A50 só no Backstage                                                           

⏺ Fica decidido: o A50 fica só no Backstage, nas etapas E3 e E6. A célula do
  Frontstage na E6 passa a dizer "espera em linha". Faço a correção no documento
  quando fecharmos todos os atores.

  ❓ Q19 - A28 (bancos terceiros): Suporte, com a lacuna L2 no Backstage?

  No cenário principal, o A28 é o banco do cidadão. Ele recebe o TED ou PIX da
  CAIXA e aceita ou rejeita o crédito (E1/E5). Há dois elementos envolvidos:
  - o que o A28 faz: a aceitação ou a devolução. É uma organização externa à
    CAIXA.
  - o que a CAIXA faz depois da devolução: se reenvia o crédito para a Poupança
    Social Digital, em quanto tempo e se avisa o MTE. Isso é a lacuna ⬚ L2,
    ainda não verificada.

  Opções:
  - (a) A28 em Processos de Suporte (E1/E5). A lacuna L2 fica no Backstage, como
    tratamento interno da CAIXA, com uma seta atravessando a Linha de Interação
    Interna do A28 para a L2.
  - (b) A28 e L2 juntos em Suporte.
  - (c) A28 no Backstage, como parte da cascata de pagamento. Isso contraria a
    D1.

  Vamos colocar o A28 em Processos de Suporte e deixar a lacuna L2 no Backstage,
  como responsabilidade da CAIXA, a opção (a)?

  ➡️ Recomendo a opção (a). A rejeição acontece fora da CAIXA, mas o que fazer 
  depois dela é decisão da CAIXA. Se a L2 descesse para Suporte com o A28, a
  falta de um fluxo depois da devolução pareceria um problema do outro banco. No
  AS-IS, é uma lacuna da própria organização focal, e isso liga a L2
  diretamente ao F4 e ao W2.

✻ Cooked for 7s · done 20:09

❯ A28 em Suporte e L2 no Backstage                                              

⏺ Fica decidido: o A28 fica em Processos de Suporte e a lacuna L2 fica no 
  Backstage, como responsabilidade da CAIXA. Uma seta liga os dois atravessando
  a Linha de Interação Interna.

  ❓ Q20 - A29 (MTE): como representar os dois papéis

  O MTE aparece de dois jeitos no blueprint:
  - papel de bastidor: gera o lote semanal (E1), analisa recursos e acertos
    (E8), é a contraparte da CAIXA no SIRCA (E7) e define as regras do
    benefício.
  - canais que o cidadão usa diretamente: CTPS Digital (A12), 158 (A10),
    Facilita, SINE (A11/63) e Ouvidoria (A56/57).

  Opções:
  - (a) A29 em Processos de Suporte, como instituição que gera o lote, analisa
    recursos e responde no SIRCA. Os canais dele aparecem no Frontstage com o
    marcador ⤴ (contato externo), cada um com seu próprio ID, sem o rótulo A29.
  - (b) A29 em Suporte e também no Frontstage, com o ID A29 nos canais.
  - (c) A29 só em Suporte. Os canais do MTE saem do diagrama.

  Vamos colocar o A29 em Processos de Suporte e representar os canais do MTE no
  Frontstage com ⤴ e IDs próprios, a opção (a)?

  ➡️ Recomendo a opção (a). Ela segue a regra que usamos para o A32 na Q14: a
  instituição fica na camada em que age por trás do serviço, e sua presença
  visível aparece pelos canais. A opção (c) apagaria o vaivém do F1, porque o
  cidadão é mandado justamente para esses canais ⤴. A opção (b) colocaria o
  mesmo ID em duas camadas sem que haja uma ação concreta diferente em cada uma.

✻ Brewed for 7s · done 20:09

❯ A29 em Suporte e canais do MTE                                                

⏺ Fica decidido: o A29 fica em Processos de Suporte. Os canais do MTE aparecem
  no Frontstage com o marcador ⤴ e cada um com seu próprio ID.

  ❓ Q21 - A21 (Dataprev): só em Processos de Suporte?

  A Dataprev opera os sistemas do MTE. Ela cruza CNIS e eSocial e, pelo Mapa de
  Atores, gera as notificações automáticas de suspensão, por meio dos motores
  A48 e A49. Duas características pesam na decisão:
  - ela não tem contato direto com o cidadão. As notificações chegam a ele pela
    CTPS Digital (A12), que é canal do MTE.
  - ela não tem ligação direta com a CAIXA no cenário principal. O que chega à
    CAIXA é o lote semanal do MTE (A29).

  Opções:
  - (a) A21 só em Processos de Suporte (E1), encadeado como eSocial (A33) →
    Dataprev (A21) → lote do MTE (A29) → Backstage da CAIXA. Nenhuma seta vai
    direto da Dataprev para a CAIXA. No desvio DV1, a notificação sobe da
    Dataprev para a CTPS Digital (A12 ⤴).
  - (b) A21 em Suporte com uma seta direta para o Backstage da CAIXA, como se a
    CAIXA lesse dados da Dataprev.

  Vamos deixar o A21 só em Processos de Suporte, sem ligação direta com a CAIXA,
  a opção (a)?

  ➡️ Recomendo a opção (a). É a ausência dessa seta que sustenta o marcador ◐
  V1: a URA não consulta a Dataprev em tempo real, só lê o lote. Desenhar uma
  ligação direta inventaria uma integração que o v3 diz não existir e apagaria a
  explicação de por que a URA não sabe a causa do problema (F2, F4).

✻ Sautéed for 7s · done 20:10

❯ A21 só em Suporte                                                             

⏺ Fica decidido: o A21 fica só em Processos de Suporte, sem nenhuma seta direta
  para a CAIXA. A cadeia é A33 → A21 → A29 → Backstage da CAIXA.

  ❓ Q22 - A12 (CTPS Digital): Frontstage ⤴, Evidência Física ou as duas?

  A CTPS Digital é o aplicativo do MTE e aparece de duas formas na jornada:
  - como canal: o cidadão faz o requerimento e consulta o status ali (E1, E8).
  - como evidência: a tela, o push e o e-mail com "parcela emitida" são a prova
    que ele guarda e mostra na ligação. Essa tela é a origem do marcador ◐ V2.

  Opções:
  - (a) Nas duas camadas. O aplicativo fica no Frontstage com o marcador ⤴
    (contato externo, MTE). A tela "emitida" fica em Evidências Físicas e é a
    única prova que o cidadão leva em E1, uma prova emitida por outra 
    instituição. O marcador ◐ V2 fica sobre a Linha de Visibilidade, abaixo
    dessa evidência.
  - (b) Só no Frontstage ⤴. A tela vira só uma descrição do canal.
  - (c) Só em Evidências Físicas. A CTPS Digital deixa de ser canal no diagrama.

  Vamos deixar o A12 no Frontstage com ⤴ e a tela "emitida" em Evidências
  Físicas, a opção (a)?

  ➡️ Recomendo a opção (a). No critério ampliado que adotamos para Evidências
  Físicas (D11), a tela "emitida" é a evidência mais importante de todo o
  blueprint, porque é o que leva o cidadão a ligar. Ela também tem uma ironia
  que vale mostrar: a única prova que o cidadão tem foi emitida pelo MTE e
  contradiz o que a CAIXA vai dizer a ele.

✻ Cogitated for 7s · done 20:10

❯ A12 no Frontstage e tela em evidências físicas                                

⏺ Fica decidido: o A12 fica no Frontstage com o marcador ⤴, e a tela "emitida" 
  fica em Evidências Físicas. É a única prova que o cidadão tem em E1, e foi
  emitida pelo MTE.

  ❓ Q23 - A15 (agência, ATM e lotérica): como representar?

  Na E8, o A15 é para onde o cidadão vai depois que a URA falha, principalmente
  para o desbloqueio cadastral (DV2), o saque ou o atendimento presencial. Duas
  questões aparecem:
  - as lotéricas são correspondentes terceirizados, não a CAIXA em si. É o mesmo
    caso do A20.
  - o atendimento na agência tem lado visível e lado invisível: o guichê, que o
    cidadão vê, e a regularização do cadastro no sistema, que ele não vê.

  Opções:
  - (a) A15 no Frontstage (E8), tratado como canal da CAIXA, incluindo as 
    lotéricas pela mesma lógica da D7. A regularização do cadastro ou o
    desbloqueio feitos na agência entram no Backstage da E8, ligados ao DV2. O
    comprovante de saque fica em Evidências Físicas.
  - (b) A15 só no Frontstage, sem ação de Backstage.
  - (c) Lotéricas separadas, com o marcador ⤴ de terceiro.

  Vamos deixar o A15 no Frontstage como canal da CAIXA, com o desbloqueio
  cadastral no Backstage da E8, a opção (a)?

  ➡️ Recomendo a opção (a). É coerente com a D7: para o cidadão, a lotérica
  também é "a CAIXA". O ⤴ fica reservado para a fronteira entre instituições,
  que é a que importa para o F1. Colocar o desbloqueio no Backstage também
  revela um contraste: a agência resolve o DV2 que a URA não consegue resolver
  na E4, mas exige que o cidadão vá até lá. É uma resolução que existe, mas não
  está no canal por onde ele entrou.

✻ Brewed for 8s · done 20:10

❯ A15 no Frontstage com desbloqueio no Backstage                                

⏺ Fica decidido: o A15 fica no Frontstage como canal da CAIXA, incluindo as 
  lotéricas. O desbloqueio cadastral fica no Backstage da E8, ligado ao DV2.

  ❓ Q24 - A10 (Alô Trabalho 158): só Frontstage ⤴, e em quais etapas?

  O 158 é um canal do MTE e entra no blueprint de duas formas:
  - E7/E8, como destino. O atendente N1 manda o cidadão "ligar para o 158", e
    ele de fato usa esse canal na E8.
  - E2, como alternativa que o cidadão descarta. Ele prefere o 0800 da CAIXA
    porque o 158 é cobrado quando se liga de celular e tem horários divergentes
    publicados pelo MTE (F6).

  Opções:
  - (a) A10 no Frontstage com ⤴ só na E8, que é onde o cidadão realmente usa o
    canal. Na E2 ele aparece apenas como anotação do F6 ("alternativa
    descartada: 158 cobrado de celular"), não como elemento de Frontstage.
  - (b) A10 no Frontstage com ⤴ na E2 e na E8.
  - (c) A10 só como anotação, sem elemento no Frontstage.

  Vamos colocar o A10 no Frontstage com ⤴ só na E8 e, na E2, mencioná-lo apenas
  na anotação do F6, a opção (a)?

  ➡️ Recomendo a opção (a). O Frontstage registra os pontos de contato que de
  fato acontecem. Na E2 o cidadão não liga para o 158, e é justamente essa não
  escolha que explica o F6. Se o 158 aparecesse no Frontstage da E2, pareceria
  que o cidadão passou por ele. Se sumisse da E8, desapareceria o destino
  concreto do vaivém do F1.

✻ Cooked for 6s · done 20:10

❯ A10 no Frontstage só na E8                                                    

⏺ Todos os 11 atores estão posicionados. Abaixo está o resumo das decisões da
  Q14 à Q24:

  ┌─────┬──────────────────┬──────────┬─────────────────────────────────────┐
  │ ID  │      Camada      │  Etapas  │               Decisão               │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │ A32 │ Backstage, dando │ E1–E8    │ Aparece no Frontstage só pelos      │
  │     │  nome à raia     │          │ canais A06, A07 e A15 (Q14)         │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │                  │          │ Só a interface. As funções que o    │
  │ A06 │ Frontstage       │ E2–E5    │ cidadão não vê ficam com outros     │
  │     │                  │          │ atores (Q15)                        │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │ Frontstage e     │          │ O diálogo é visível, a consulta sem │
  │ A07 │ Backstage        │ E7       │  acesso de escrita não é. O ◐ V3    │
  │     │                  │          │ fica entre as duas (Q16)            │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │ A20 │ Backstage e      │ E6–E7    │ A operação fica no Backstage, os    │
  │     │ Suporte          │          │ contratos em Suporte (Q17)          │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │ A50 │ Backstage        │ E3, E6   │ Sai do Frontstage da E6 (Q18)       │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │                  │          │ A lacuna ⬚ L2 fica no Backstage,    │
  │ A28 │ Suporte          │ E1, E5   │ ligada ao A28 por uma seta que      │
  │     │                  │          │ atravessa a Linha de Interação      │
  │     │                  │          │ Interna (Q19)                       │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │                  │ E1, E5,  │ Os canais do MTE aparecem no        │
  │ A29 │ Suporte          │ E7, E8   │ Frontstage com ⤴ e IDs próprios     │
  │     │                  │          │ (Q20)                               │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │ A21 │ Suporte          │ E1       │ Cadeia A33 → A21 → A29 → CAIXA, sem │
  │     │                  │          │  seta direta para a CAIXA (Q21)     │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │ Frontstage ⤴ e   │          │ A tela "emitida" é a única prova    │
  │ A12 │ Evidências       │ E1, E8   │ que o cidadão leva em E1 (Q22)      │
  │     │ Físicas          │          │                                     │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │     │ Frontstage, com  │          │ Inclui as lotéricas. O desbloqueio  │
  │ A15 │ ação no          │ E8       │ cadastral fica no Backstage e liga  │
  │     │ Backstage        │          │ ao DV2 (Q23)                        │
  ├─────┼──────────────────┼──────────┼─────────────────────────────────────┤
  │ A10 │ Frontstage ⤴     │ E8       │ Na E2 aparece só na anotação do F6  │
  │     │                  │          │ (Q24)                               │
  └─────┴──────────────────┴──────────┴─────────────────────────────────────┘

  Para o D_service_blueprint_asis.md ficar de acordo com essas decisões, faltam
  estas mudanças:

  1. Nova subseção 1.4, "Atores por camada", com a tabela acima. Também
     acrescento as decisões D13–D23 na tabela 1.2.
  2. Raia Backstage: o título passa a ser "Backstage (A32 CAIXA + A20/A84)".
  3. E6: no Frontstage, "Fila eletrônica (DAC)" passa a ser "Espera em linha
     para atendimento humano". No Backstage, a célula passa a mencionar o "DAC
     (A50)". Vale para a matriz e para o Mermaid.
  4. E7: "scripts e monitoria do A20" sai de Processos de Suporte e vai para o
     Backstage, porque é operação. Em Suporte fica só o contrato.
  5. E1: na célula de Suporte, a Dataprev passa a aparecer com o ID A21.
  6. Mermaid: entra a seta do banco A28 para a lacuna L2.
  7. E8: o Backstage ganha "desbloqueio e regularização cadastral na agência
     (A15) ✓", que vem do v3, E8(a)(2). Vale para a matriz e para o Mermaid.
  8. F6 na E2: a anotação passa a dizer "158 descartado: cobrado de celular".
     Vale para a matriz e para o Mermaid.

  Faço essas oito mudanças no D_service_blueprint_asis.md?

✻ Sautéed for 17s · done 20:11

❯ sim, aplique as oito mudanças no D_service_blueprint_asis.md                  

⏺ Update(D_service_blueprint_asis.md)  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ Update(D_service_blueprint_asis.md)
  ⎿  File not found

⏺ The file seems to have vanished; checking the directory.

⏺ Bash(cd /Users/jonascecilio/idp-tdg && ls -la exercicio-3.1/ && find . -name
      'D_service_blueprint*' 2>/dev/null; git -C exercicio-3.1 status --short |
      head)
  ⎿  total 688
     drwxr-xr-x@ 14 jonascecilio  staff    448 20 dez 20:05 .
     drwxr-xr-x@ 16 jonascecilio  staff    512 20 dez 19:27 ..
     … +19 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/jonascecilio/idp-tdg/exercicio-3.1

⏺ Bash(head -8 C_blueprint_asis.md; echo ----; head -15 D_diagrama_asis.md; echo
      ----; grep -n '^#' C_blueprint_asis.md D_diagrama_asis.md; git log
      --oneline -3; git s…)
  ⎿  # Service Blueprint AS-IS — Atendimento ao Seguro-Desemprego pela URA
     da CAIXA
     … +54 lines (ctrl+o to expand)

⏺ O arquivo foi renomeado para C_blueprint_asis.md e já está no commit 79621bc,
  ao lado de um D_diagrama_asis.md novo. As oito mudanças vão para o
  C_blueprint_asis.md.

  Read 2 files (ctrl+o to expand)

❯ grave novamente o arquivo completo                                            

⏺ Vou gravar de novo o C_blueprint_asis.md inteiro, com as oito mudanças
  incluídas.
⏺ Write(C_blueprint_asis.md)
  ⎿  Added 82 lines, removed 41 lines
       5  **Organização focal:** CAIXA Econômica Federal (`A32`)
       6  **Data de referência do AS-IS:** dezembro de 2026
       7  **Fonte de evidências:** `B_relatorio_assistente_v3.md` (dorava
          nte **v3**). As referências "Ref. N" seguem a numeração da Seçã
          o 7 do v3.
       8 -**Registro das decisões de modelagem:** `C_grill_transcript.md`
       8 +**Registro das decisões de modelagem:** `C_grill_transcript.md`
         +. As perguntas Q1–Q13 definem o modelo, e as perguntas Q14–Q24 
         +definem em que camada fica cada ator.                          
       9  **Diagrama da jornada (Parte D):** `D_diagrama_asis.md`
      10  **Nome do arquivo:** no grill-me (Q13) o nome combinado foi `D_
          service_blueprint_asis.md`. Ele foi renomeado para `C_blueprint
          _asis.md`, que é o nome exigido pelo enunciado do exercício 3.1
          . O conteúdo não mudou.
      11 
     ...
      38  | D10 | **Todos os fail points entram, com a numeração do v3.**
           | Os do caminho principal ficam no fluxo central, os dos desvi
          os nas ramificações e os de variação nas notas. A cor do marcad
          or indica a gravidade. |
      39  | D11 | **Evidências Físicas com critério ampliado.** | Conta c
          omo evidência física *qualquer elemento perceptível que o cidad
          ão pode reter ou citar como prova*. A linha **"Prova que o cida
          dão leva"** fica vazia quando não há prova, e esse vazio é regi
          strado como achado. |
      40  | D12 | **Marcador ◐ de visibilidade enganosa.** | Usado em trê
          s casos sobre a Linha de Visibilidade (V1–V3), cada um ligado a
          o fail point que provoca. |
      41 +| D13 | **`A32` fica no Backstage e dá nome à raia.** | No Fron
         +tstage, a CAIXA aparece só pelos canais `A06`, `A07` e `A15`. |
      42 +| D14 | **`A06` fica só no Frontstage (E2–E5).** | As funções q
         +ue o cidadão não vê ficam no Backstage com seus próprios atores
         + (`A50`, sistema interno de consulta). |                       
      43 +| D15 | **`A07` aparece nas duas camadas.** | O diálogo fica no
         + Frontstage e a consulta sem acesso de escrita no Backstage. A 
         +Linha de Visibilidade passa entre as duas ações dele, no ponto 
         +do ◐ V3. |                                                     
      44 +| D16 | **`A20` tem dois papéis em duas camadas.** | A operação
         + (supervisão, *skill*, scripts e monitoria aplicados) fica no B
         +ackstage. Os contratos ficam em Suporte. |                     
      45 +| D17 | **`A50` fica só no Backstage (E3, E6).** | O Frontstage
         + da E6 mostra só a espera em linha. |                          
      46 +| D18 | **`A28` fica em Suporte e a lacuna L2 no Backstage.** |
         + Uma seta liga `A28` → ⬚ L2 atravessando a Linha de Interação I
         +nterna. O que fazer depois da devolução é responsabilidade da C
         +AIXA. |                                                        
      47 +| D19 | **`A29` fica em Suporte.** | Os canais do MTE aparecem 
         +no Frontstage com ⤴ e IDs próprios. |                          
      48 +| D20 | **`A21` fica só em Suporte.** | Cadeia `A33` → `A21` → 
         +`A29` → Backstage da CAIXA, sem seta direta da Dataprev para a 
         +CAIXA. Isso sustenta o ◐ V1. |                                 
      49 +| D21 | **`A12` fica no Frontstage ⤴ e em Evidências Físicas.**
         + | A tela "emitida" é a única prova que o cidadão leva em E1, e
         + foi emitida por outra instituição. |                          
      50 +| D22 | **`A15` fica no Frontstage como canal da CAIXA, incluin
         +do as lotéricas.** | O desbloqueio e a regularização cadastral 
         +feitos na agência ficam no Backstage da E8, ligados ao DV2. |  
      51 +| D23 | **`A10` fica no Frontstage ⤴ só na E8.** | Na E2, o 158
         + aparece só na anotação do F6, como alternativa descartada. |  
      52 
      42 -**Implicação de D1 que não foi decidida explicitamente:** a CTP
         -S Digital (`A12`), o Alô Trabalho 158 (`A10`), a Plataforma Fac
         -ilita e o SINE (`A11/63`) são pontos de contato do **MTE**, não
         - da CAIXA. Eles aparecem no Frontstage com o marcador **⤴ (cont
         -ato externo)**. Ficam acima da Linha de Visibilidade, porque o 
         -cidadão os vê, mas fora da organização focal. É assim que o blu
         -eprint mostra o cidadão atravessando a fronteira entre institui
         -ções sem passar por um protocolo comum.                        
      53 +**Implicação de D1 que não foi decidida explicitamente:** a CTP
         +S Digital (`A12`), o Alô Trabalho 158 (`A10`), a Plataforma Fac
         +ilita e o SINE (`A11/63`) são pontos de contato do **MTE**, não
         + da CAIXA. Eles aparecem no Frontstage com o marcador **⤴ (cont
         +ato externo)**. Ficam acima da Linha de Visibilidade, porque o 
         +cidadão os vê, mas fora da organização focal. É assim que o blu
         +eprint mostra o cidadão atravessando a fronteira entre institui
         +ções sem passar por um protocolo comum. As decisões D19, D21 e 
         +D23 confirmaram essa regra.                                    
      54 
      55  ### 1.3 Legenda
      56 
     ...
      67  | **NV** | Nota de variação para outros públicos |
      68  | ∅ | Ausência de prova. O vazio é o achado. |
      69 
      70 +### 1.4 Atores por camada                                      
      71 +                                                               
      72 +| ID | Ator | Camada | Etapas | Observação |                   
      73 +|---|---|---|---|---|                                          
      74 +| `A32` | CAIXA | **Backstage**, dando nome à raia | E1–E8 | Ap
         +arece no Frontstage só pelos canais `A06`, `A07` e `A15` (D13) 
         +|                                                              
      75 +| `A06` | URA CAIXA Cidadão | **Frontstage** | E2–E5 | Só a int
         +erface (D14) |                                                 
      76 +| `A07` | Atendente N1 | **Frontstage** e **Backstage** | E7 | 
         +O diálogo é visível, a consulta sem escrita não é. ◐ V3 entre a
         +s duas (D15) |                                                 
      77 +| `A20` | Empresas de call center | **Backstage** (operação) e 
         +**Suporte** (contratos) | E6–E7 | D16 |                        
      78 +| `A50` | Roteamento / DAC | **Backstage** | E3, E6 | D17 |    
      79 +| `A28` | Bancos terceiros | **Suporte** | E1, E5 | → ⬚ L2 no B
         +ackstage (D18) |                                               
      80 +| `A29` | MTE | **Suporte** | E1, E5, E7, E8 | Canais no Fronts
         +tage com ⤴ (D19) |                                             
      81 +| `A21` | Dataprev | **Suporte** | E1 | Sem seta direta para a 
         +CAIXA (D20) |                                                  
      82 +| `A12` | CTPS Digital | **Frontstage ⤴** e **Evidências Física
         +s** | E1, E8 | Tela "emitida" (D21) |                          
      83 +| `A15` | Agência, ATM e lotérica | **Frontstage**, com ação no
         + **Backstage** | E8 | Desbloqueio cadastral no Backstage (D22) 
         +|                                                              
      84 +| `A10` | Alô Trabalho 158 | **Frontstage ⤴** | E8 | Na E2, só 
         +na anotação do F6 (D23) |                                      
      85 +                                                               
      86  ---
      87 
      88  ## 2. Matriz do blueprint (etapas × camadas)
     ...
       91 
       92  | Camada | **E1** Gatilho em casa | **E2** Discagem e saudação
            | **E3** Menu da URA | **E4** Identificação | **E5** Consulta
            automatizada | **E6** Fila para humano | **E7** Atendimento N
           1 | **E8** Desfecho ou recontato |
       93  |---|---|---|---|---|---|---|---|---|
       67 -| **Evidências Físicas** | Tela, push e e-mail da CTPS Digital
          - com "parcela emitida" ✓; extrato zerado ou CAIXA Tem sem sald
          -o ~; guia SD/CD ✓; 0800 divulgado nos apps ✓ | Tom de chamada;
          - saudação gravada "CAIXA Cidadão" ✓ (texto literal ?) | Locuçã
          -o das opções: opção 2 "Programas Sociais" ✓; opções 1, 5 e 9→1
          - ?; tons DTMF ~ | Pedido de CPF/PIS/NIS por voz ✓ | Locução de
          - status da parcela ✓ (voz gravada ou sintética ?) | Música e a
          -visos gravados ~; aviso de fora do expediente ✓; tempo estimad
          -o de espera ? | Voz do atendente N1 ✓; instrução verbal "procu
          -re o MTE, o 158, o Facilita, o SINE ou a agência" ~ | Extrato 
          -ou crédito no CAIXA Tem ✓; comprovante de saque ✓; protocolo d
          -o Facilita ✓; resposta padrão no Reclame Aqui ✓ |             
       68 -| ↳ *Prova que o cidadão leva* | Print da tela "emitida" (prov
          -a de outra instituição, o MTE) | ∅ | ∅ | ∅ | ∅ — protocolo ou 
          -SMS ? **⬚ L3** | ∅ | Protocolo falado ? **⬚ L3** | Só nos cana
          -is de escalada (Ouvidoria, Procon, Facilita) |                
       94 +| **Evidências Físicas** | Tela, push e e-mail da CTPS Digital
          + (`A12`) com "parcela emitida" ✓; extrato zerado ou CAIXA Tem 
          +sem saldo ~; guia SD/CD ✓; 0800 divulgado nos apps ✓ | Tom de 
          +chamada; saudação gravada "CAIXA Cidadão" ✓ (texto literal ?) 
          +| Locução das opções: opção 2 "Programas Sociais" ✓; opções 1,
          + 5 e 9→1 ?; tons DTMF ~ | Pedido de CPF/PIS/NIS por voz ✓ | Lo
          +cução de status da parcela ✓ (voz gravada ou sintética ?) | Mú
          +sica e avisos gravados ~; aviso de fora do expediente ✓; tempo
          + estimado de espera ? | Voz do atendente N1 ✓; instrução verba
          +l "procure o MTE, o 158, o Facilita, o SINE ou a agência" ~ | 
          +Extrato ou crédito no CAIXA Tem ✓; comprovante de saque ✓; pro
          +tocolo do Facilita ✓; resposta padrão no Reclame Aqui ✓ |     
       95 +| ↳ *Prova que o cidadão leva* | Print da tela "emitida" (`A12
          +`), prova de outra instituição, o MTE | ∅ | ∅ | ∅ | ∅ — protoc
          +olo ou SMS ? **⬚ L3** | ∅ | Protocolo falado ? **⬚ L3** | Só n
          +os canais de escalada (Ouvidoria, Procon, Facilita) |         
       96  | **Ações do Cidadão (`A01`)** | Passam os 30 dias sem crédito
            ✓; vê "emitida" sem dinheiro na conta ~; testa apps ou WhatsA
           pp e decide ligar ~ | Disca 0800 726 0207, gratuito de fixo e
           celular ✓ | Escuta as opções e digita, procurando "Seguro-Dese
           mprego" ou "atendente" ~ | Digita CPF ou PIS ✓ | Ouve "parcela
            emitida/paga" sem saber a causa; pede humano ~ | Aguarda; a l
           igação pode cair; desiste ou tenta em outro horário ~ | Repete
            CPF e o relato ~; anota que deve "procurar o MTE ou a agência
           " ~ | Espera a próxima terça-feira de lote, vai à agência, aci
           ona o MTE ou o empregador, reclama ou **liga de novo (→ E2)**
           ~ |
       97  | **═ Linha de Interação ═** | | | | | | | | |
       71 -| **Frontstage** | CAIXA Tem e CAIXA Trabalhador (`A14/91`) ✓;
          - WhatsApp CAIXA (`A47`) ✓ (cobertura do Seguro-Desemprego ?); 
          -**⤴** CTPS Digital (`A12`, MTE) ✓ | URA CAIXA Cidadão (`A06`, 
          -24h por dia) ✓ | Árvore da URA (IVR) compartilhada entre PIS, 
          -Seguro-Desemprego, FGTS, Cartão e Programas Sociais ✓ | Captur
          -a de dígitos ou voz da URA ~ | Locução automatizada (`A06`) ✓ 
          -| Fila eletrônica (DAC) ~; humano de segunda a sexta das 8h às
          - 21h e aos sábados das 10h às 16h ✓ | Atendente N1 (`A07`), te
          -rceirizado (`A20`), falando como CAIXA ✓ | Agência, ATM ou lot
          -érica (`A15`) ✓; SAC/Ouvidoria CAIXA (`A09`) ✓; **⤴** 158 (`A1
          -0`), Facilita, SINE (`A11/63`), Ouvidoria MTE (`A56/57`) ✓ |  
       98 +| **Frontstage** | CAIXA Tem e CAIXA Trabalhador (`A14/91`) ✓;
          + WhatsApp CAIXA (`A47`) ✓ (cobertura do Seguro-Desemprego ?); 
          +**⤴** CTPS Digital (`A12`, MTE) ✓ | URA CAIXA Cidadão (`A06`, 
          +24h por dia) ✓ | Árvore da URA (`A06`) compartilhada entre PIS
          +, Seguro-Desemprego, FGTS, Cartão e Programas Sociais ✓ | Capt
          +ura de dígitos ou voz da URA (`A06`) ~ | Locução automatizada 
          +(`A06`) ✓ | Espera em linha para atendimento humano ~; humano 
          +de segunda a sexta das 8h às 21h e aos sábados das 10h às 16h 
          +✓ | Atendente N1 (`A07`), terceirizado (`A20`), falando como C
          +AIXA ✓ | Agência, ATM ou lotérica (`A15`) ✓; SAC/Ouvidoria CAI
          +XA (`A09`) ✓; **⤴** 158 (`A10`), Facilita, SINE (`A11/63`), Ou
          +vidoria MTE (`A56/57`) ✓ |                                    
       99  | **═ Linha de Visibilidade ═** | **◐ V2** "emitida" esconde a
            cadeia bancária | | | | **◐ V1** "aguarde, estamos consultand
           o" esconde que só se lê o último lote | | **◐ V3** a voz "CAIX
           A" esconde que o `A07` não pode alterar nada | |
       73 -| **Backstage (CAIXA + `A20`/`A84`)** | Recebe o lote semanal 
          -✓; batimento CPF ✓; cascata de pagamento: conta do lote (TED/P
          -IX ao `A28`) → Poupança → Conta Corrente → Poupança Social Dig
          -ital → saque ✓ | Recepção na rede 0800 e roteamento entre cent
          -rais multisites ~ | Roteamento (`A50`) por programa ~ | Consul
          -ta à base NIS e ao sistema interno; batimento com a Receita Fe
          -deral; bloqueio preventivo se houver divergência ✓ | Leitura s
          -omente-consulta do **último lote** ✓; não lê a Dataprev em tem
          -po real ~; **⬚ L2** devolução pelo `A28` ? | Distribuição por 
          -*skill* entre as posições do `A20` ~; trava automática fora do
          - horário ~ | `A07` consulta lote, conta e bloqueios ~, **sem a
          -cesso de escrita** no MTE ✓; **⬚ L1** existe N2 interno? ? | A
          -rquivos de retorno CAIXA → MTE ✓; estorno à Conta Suprimento ✓
          -; **⬚ L2** reenvio automático? ? |                            
      100 +| **Backstage (`A32` CAIXA + `A20`/`A84`)** | Recebe o lote se
          +manal ✓; batimento CPF ✓; cascata de pagamento: conta do lote 
          +(TED/PIX ao `A28`) → Poupança → Conta Corrente → Poupança Soci
          +al Digital → saque ✓ | Recepção na rede 0800 e roteamento entr
          +e centrais multisites ~ | Roteamento (`A50`) por programa ~ | 
          +Consulta à base NIS e ao sistema interno; batimento com a Rece
          +ita Federal; bloqueio preventivo se houver divergência ✓ | Lei
          +tura somente-consulta do **último lote** ✓; não lê a Dataprev 
          +em tempo real ~; **⬚ L2** devolução pelo `A28` ? | DAC (`A50`)
          + distribui por *skill* entre as posições do `A20` ~; trava aut
          +omática fora do horário ~ | `A07` consulta lote, conta e bloqu
          +eios ~, **sem acesso de escrita** no MTE ✓; scripts e monitori
          +a do `A20` ~; **⬚ L1** existe N2 interno? ? | Arquivos de reto
          +rno CAIXA → MTE ✓; estorno à Conta Suprimento ✓; desbloqueio e
          + regularização cadastral na agência (`A15`) ✓ (DV2); **⬚ L2** 
          +reenvio automático? ? |                                       
      101  | **═ Linha de Interação Interna ═** | | | | | | | | |
       75 -| **Processos de Suporte (externos + contratos)** | Empregador
          - (`A33`) envia a dispensa pelo eSocial ✓ → Dataprev cruza CNIS
          - e eSocial ✓ → MTE (`A29`) gera o lote semanal ✓; FAT repassa 
          -à CAIXA em D-3 úteis ✓; `A28` aceita ou rejeita o crédito ~ | 
          -Contrato nº 11/2021 MTE–CAIXA (URA a R$ 0,68, sem item para at
          -endimento humano, vencido em 04/2026) ✓; contrato 2026 (tarifa
          - ?) | Manutenção da árvore e dos scripts pelo `A84` ~ (contrat
          -o vigente ?) | Base CPF da Receita Federal ✓; governança LGPD 
          -(`A67`) ✓ | Troca de arquivos em lote: MTE → CAIXA semanal; CA
          -IXA → MTE diária e semanal ✓ | Contratos multisites com o `A20
          -` (ex.: Plansul 2021–2024) ✓; contratos 2026 ? | Canal SIRCA, 
          -institucional entre CAIXA e MTE ✓; scripts e monitoria do `A20
          -` ~ | Análise de recurso ou acerto no MTE → novo lote ✓ (prazo
          - ?); TCU, CGU, BCB, Procon, DPU e Justiça ✓ |                 
       76 -| **Fail points** | **F4** 🟠; DV1 **F2** 🔴; DV2 **F5** 🟠 | 
          -**F6** 🟠; **F11** ⚪; NV **F7** 🟠 | **F10** 🟡; NV **F7** 🟠
          - | DV2 **F5** 🟠; NV **F7** 🟠 | **F4** 🟠; DV1 **F2** 🔴 | **
          -F8** 🟡; **F10** 🟡; **F11** ⚪ | **F1** 🔴; **F9** ⚪; **F8**
          - 🟡; DV1 **F2** 🔴; DV2 **F5** 🟠 | **F1** 🔴; **F3** 🔴; **F1
          -2** ⚪; DV2 **F5** 🟠 |                                       
      102 +| **Processos de Suporte (externos + contratos)** | Empregador
          + (`A33`) envia a dispensa pelo eSocial ✓ → Dataprev (`A21`) cr
          +uza CNIS e eSocial ✓ → MTE (`A29`) gera o lote semanal ✓; FAT 
          +repassa à CAIXA em D-3 úteis ✓; `A28` aceita ou rejeita o créd
          +ito ~ | Contrato nº 11/2021 MTE–CAIXA (URA a R$ 0,68, sem item
          + para atendimento humano, vencido em 04/2026) ✓; contrato 2026
          + (tarifa ?) | Manutenção da árvore e dos scripts pelo `A84` ~ 
          +(contrato vigente ?) | Base CPF da Receita Federal ✓; governan
          +ça LGPD (`A67`) ✓ | Troca de arquivos em lote: MTE (`A29`) → C
          +AIXA semanal; CAIXA → MTE diária e semanal ✓ | Contratos multi
          +sites com o `A20` (ex.: Plansul 2021–2024) ✓; contratos 2026 ?
          + | Canal SIRCA, institucional entre CAIXA e MTE (`A29`) ✓; con
          +tratos do `A20` que preveem scripts e monitoria ✓ | Análise de
          + recurso ou acerto no MTE (`A29`) → novo lote ✓ (prazo ?); TCU
          +, CGU, BCB, Procon, DPU e Justiça ✓ |                         
      103 +| **Fail points** | **F4** 🟠; DV1 **F2** 🔴; DV2 **F5** 🟠 | 
          +**F6** 🟠 (158 descartado: cobrado de celular); **F11** ⚪; NV
          + **F7** 🟠 | **F10** 🟡; NV **F7** 🟠 | DV2 **F5** 🟠; NV **F7
          +** 🟠 | **F4** 🟠; DV1 **F2** 🔴 | **F8** 🟡; **F10** 🟡; **F1
          +1** ⚪ | **F1** 🔴; **F9** ⚪; **F8** 🟡; DV1 **F2** 🔴; DV2 *
          +*F5** 🟠 | **F1** 🔴; **F3** 🔴; **F12** ⚪; DV2 **F5** 🟠 |  
      104  | **Espera e tempos** | Referência: crédito em até 30 dias ✓ (
           gatilho) | — | — | — | — | **W1** ⏳ | — | **W2** ⏳ · laço **
           W3** ⏳ |
      105 
      106  ### 2.1 Pontos de espera e tempos de referência
     ...
      115 
      116  | Marcador | Etapa | O que o cidadão vê (acima da linha) | O q
           ue acontece de fato (abaixo da linha) | Fail point provocado |
      117  |---|---|---|---|---|
       91 -| **◐ V1** | E5 | Locução do tipo *"aguarde, estamos consultan
          -do"*, que sugere consulta em tempo real ~ | Leitura somente-co
          -nsulta do **último lote semanal**, sem acesso à Dataprev ✓/~ |
          - **F4** |                                                     
      118 +| **◐ V1** | E5 | Locução do tipo *"aguarde, estamos consultan
          +do"*, que sugere consulta em tempo real ~ | Leitura somente-co
          +nsulta do **último lote semanal**, sem acesso à Dataprev (`A21
          +`) ✓/~ | **F4** |                                             
      119  | **◐ V2** | E1/E5 | Status **"parcela emitida"** na CTPS Digi
           tal (`A12`, ⤴ MTE) ✓ | Cadeia bancária até a 1ª terça-feira, m
           ais a possível devolução pelo `A28`, cujo fluxo posterior é ?
           (**⬚ L2**) | **F4** |
       93 -| **◐ V3** | E7 | Atendente que fala **em nome da CAIXA** ✓ | 
          -Funcionário terceirizado (`A20`) **sem acesso de escrita** e s
          -em competência sobre o mérito ✓ | **F1** |                    
      120 +| **◐ V3** | E7 | Atendente (`A07`) que fala **em nome da CAIX
          +A** ✓ | O mesmo `A07`, funcionário terceirizado (`A20`), consu
          +lta o sistema **sem acesso de escrita** e sem competência sobr
          +e o mérito ✓ | **F1** |                                       
      121 
      122  ### 2.3 Lacunas de bastidor (⬚)
      123 
      124  | Lacuna | Etapa | Pergunta em aberto (v3 Seção 6) | O que mud
           a no desenho quando for respondida |
      125  |---|---|---|---|
      126  | **⬚ L1** Retaguarda N2 da CAIXA | E7 | Item 3: existe N2 int
           erno para estornos e bloqueios antes do SIRCA? Qual o prazo? |
            Se existir, surge uma camada interna entre o `A07` e a Linha
           de Interação Interna. Se não existir, o fluxo sai do N1 direto
            para o MTE, e o F1 se agrava. |
      100 -| **⬚ L2** Fluxo após devolução pelo `A28` | E5, E8 | Item 4: 
          -há reenvio automático para a Poupança Social Digital? Em quant
          -os dias? O MTE é notificado? | Define se a ausência de crédito
          - na E5 é passageira (W2 basta) ou exige que o cidadão aja (DV 
          -para agência ou MTE). |                                       
      127 +| **⬚ L2** Fluxo após devolução pelo `A28` | E5, E8 | Item 4: 
          +há reenvio automático para a Poupança Social Digital? Em quant
          +os dias? O MTE é notificado? | Define se a ausência de crédito
          + na E5 é passageira (W2 basta) ou exige que o cidadão aja (DV 
          +para agência ou MTE). A devolução vem do `A28`, em Suporte, ma
          +s o tratamento é da CAIXA (D18). |                            
      128  | **⬚ L3** Protocolo | E5, E7 | Item 2: a URA ou o N1 geram pr
           otocolo? Entregam por SMS? Permite retomar o atendimento? | Se
            não houver, a linha "Prova que o cidadão leva" fica vazia em
           E2–E7, e isso explica o F9 e o F12. |
      129 
      130  ### 2.4 Desvios e notas de variação
      131 
      132  | Código | Gatilho | Onde sai do cenário principal | Para onde
            vai | Fail points |
      133  |---|---|---|---|---|
      107 -| **DV1** Divergência no eSocial/CNIS | Empregador (`A33`) env
          -ia dados inconsistentes; a Dataprev gera notificação ~ | E1 (n
          -otificação na CTPS Digital), E5 (a URA não explica a causa) | 
          -E7 → E8: ⤴ Facilita, recurso ou retificação pelo empregador | 
          -**F2** 🔴 |                                                   
      108 -| **DV2** Bloqueio cadastral ou validação facial | Batimento c
          -om a Receita Federal ✓; falha de selfie no CAIXA Tem ~ | E1 (C
          -AIXA Tem travado), E4 (bloqueio preventivo) | E7 → E8: agência
          - física (`A15`) | **F5** 🟠 |                                 
      134 +| **DV1** Divergência no eSocial/CNIS | Empregador (`A33`) env
          +ia dados inconsistentes; a Dataprev (`A21`) gera notificação ~
          + | E1 (notificação na CTPS Digital), E5 (a URA não explica a c
          +ausa) | E7 → E8: ⤴ Facilita, recurso ou retificação pelo empre
          +gador | **F2** 🔴 |                                           
      135 +| **DV2** Bloqueio cadastral ou validação facial | Batimento c
          +om a Receita Federal ✓; falha de selfie no CAIXA Tem ~ | E1 (C
          +AIXA Tem travado), E4 (bloqueio preventivo) | E7 → E8: agência
          + física (`A15`), onde o desbloqueio é feito no Backstage | **F
          +5** 🟠 |                                                      
      136  | **NV `A45`/`A46`** | Idoso ou baixo letramento; pessoa surda
            ou com deficiência de fala | E2–E4 (voz e DTMF) | 0800 726 24
           92 (texto/TTY ?), Libras por vídeo (`A62/08`, cobertura ?), fa
           miliar (`A60`) | **F7** 🟠 |
      137  | **NV `A03`** Pescador (Seguro-Defeso) | Regime dividido entr
           e INSS e MTE desde 01/11/2025 ✓ | E1, E5, E7, E8 | Pagamento n
           a 2ª terça-feira ✓; biometria, CadÚnico, Reap | **FB1** 🔴 |
      138  | **NV doméstico** | Janela de 90 dias; recolhimento omitido p
           elo empregador ✓ | E1, E8 | Prazo menor no W3 | **FB2** 🟠 |
     ...
      158 
      159    subgraph EF["EVIDÊNCIAS FÍSICAS"]
      160      direction LR
      134 -    ef1["E1 · Push/tela CTPS: 'parcela emitida' ✓"]:::conf    
      161 +    ef1["E1 · Push/tela CTPS A12: 'parcela emitida' ✓"]:::conf
      162      ef2["E2 · Saudação 'CAIXA Cidadão' ✓"]:::conf
      163      ef3["E3 · Menu narrado (opções além da 2: ?)"]:::nv
      164      ef4["E4 · Pedido de CPF/PIS ✓"]:::conf
     ...
      187 
      188    subgraph FS["FRONTSTAGE"]
      189      direction LR
      163 -    fs1["E1 · CAIXA Tem / WhatsApp ✓ + ⤴ CTPS Digital (MTE)"]:
          -::conf                                                        
      190 +    fs1["E1 · CAIXA Tem / WhatsApp ✓ + ⤴ CTPS Digital A12 (MTE
          +)"]:::conf                                                    
      191      fs2["E2 · URA A06 ✓"]:::conf
      165 -    fs3["E3 · Menu multiprogramas ✓"]:::conf                  
      166 -    fs4["E4 · Captura DTMF/voz ~"]:::inf                      
      167 -    fs5["E5 · Locução automatizada ✓"]:::conf                 
      168 -    fs6["E6 · Fila DAC ~ · seg–sex 8h–21h, sáb 10h–16h ✓"]:::i
          -nf                                                            
      169 -    fs7["E7 · Atendente N1 (A07/A20) ✓"]:::conf               
      170 -    fs8["E8 · Agência A15, SAC A09 ✓ + ⤴ 158, Facilita, SINE"]
          -:::conf                                                       
      192 +    fs3["E3 · Menu multiprogramas A06 ✓"]:::conf              
      193 +    fs4["E4 · Captura DTMF/voz A06 ~"]:::inf                  
      194 +    fs5["E5 · Locução automatizada A06 ✓"]:::conf             
      195 +    fs6["E6 · Espera em linha ~ · humano seg–sex 8h–21h, sáb 1
          +0h–16h ✓"]:::inf                                              
      196 +    fs7["E7 · Atendente N1 A07 (A20) ✓"]:::conf               
      197 +    fs8["E8 · Agência A15, SAC A09 ✓ + ⤴ 158 A10, Facilita, SI
          +NE"]:::conf                                                   
      198    end
      199 
      200    LV["═══ LINHA DE VISIBILIDADE ═══"]:::linha
      201 
      175 -  subgraph BS["BACKSTAGE (CAIXA + A20/A84)"]                  
      202 +  subgraph BS["BACKSTAGE (A32 CAIXA + A20/A84)"]              
      203      direction LR
      204      bs1["E1 · Recebe lote; cascata de pagamento ✓"]:::conf
      205      bs2["E2 · Roteamento multisites ~"]:::inf
      206      bs3["E3 · Roteamento A50 por programa ~"]:::inf
      207      bs4["E4 · NIS + batimento Receita ✓"]:::conf
      208      bs5["E5 · Leitura somente-consulta do último lote ✓"]:::co
           nf
      182 -    bs6["E6 · Distribuição por skill ~"]:::inf                
      183 -    bs7["E7 · N1 consulta, sem escrita no MTE ✓"]:::conf      
      209 +    bs6["E6 · DAC A50: distribuição por skill (A20) ~"]:::inf 
      210 +    bs7["E7 · A07 consulta, sem escrita no MTE ✓"]:::conf     
      211 +    bs7b["E7 · Scripts e monitoria A20 ~"]:::inf              
      212      bs8["E8 · Retorno CAIXA→MTE; estorno ✓"]:::conf
      213 +    bs8b["E8 · Desbloqueio cadastral na agência A15 ✓ (DV2)"]:
          +::conf                                                        
      214      L1["⬚ L1 · N2 interno da CAIXA? ?"]:::nv
      215      L2["⬚ L2 · Reenvio após devolução A28? ?"]:::nv
      216      bs7 -.-> L1
     ...
      222 
      223    subgraph PS["PROCESSOS DE SUPORTE (externos + contratos)"]
      224      direction LR
      196 -    ps1["E1 · eSocial (A33) → Dataprev → lote semanal MTE ✓"]:
          -::conf                                                        
      225 +    ps1["E1 · eSocial (A33) → Dataprev (A21) → lote semanal MT
          +E (A29) ✓"]:::conf                                            
      226      psb["E1/E5 · Banco A28 aceita/rejeita ~"]:::inf
      227      ps2["E2 · Contrato 11/2021 (URA R$ 0,68) ✓"]:::conf
      228      ps3["E3 · Manutenção da URA (A84) ~"]:::inf
      229      ps4["E4 · Base CPF Receita; LGPD ✓"]:::conf
      230      ps5["E5 · Troca de arquivos em lote ✓"]:::conf
      231      ps6["E6 · Contratos multisites A20 ✓"]:::conf
      203 -    ps7["E7 · SIRCA CAIXA–MTE ✓"]:::conf                      
      204 -    ps8["E8 · Recurso/acerto MTE → novo lote ✓"]:::conf       
      232 +    ps7["E7 · SIRCA CAIXA–MTE (A29) ✓; contratos A20 ✓"]:::con
          +f                                                             
      233 +    ps8["E8 · Recurso/acerto MTE (A29) → novo lote ✓"]:::conf 
      234    end
      235 
      236    EF ~~~ AC ~~~ LI ~~~ FS ~~~ LV ~~~ BS ~~~ LII ~~~ PS
     ...
      239    ac2 --> fs2
      240    ac5 --> fs5
      241    ac7 --> fs7
      242 +  ac8 --> fs8                                                 
      243    fs5 --> bs5
      244 +  fs6 --> bs6                                                 
      245    fs7 --> bs7
      246 +  fs8 --> bs8b                                                
      247    bs1 --> psb
      248 +  psb -- "devolução do crédito" --> L2                        
      249    bs4 --> ps4
      250    bs5 --> ps5
      251    bs7 --> ps7
     ...
      261    F2["F2 🔴 DV1 eSocial/CNIS"]:::critica
      262    F4["F4 🟠 'emitida' × sem crédito"]:::alta
      263    F5["F5 🟠 DV2 bloqueio/selfie"]:::alta
      231 -  F6["F6 🟠 0800 × 158"]:::alta                               
      264 +  F6["F6 🟠 0800 × 158 (158 descartado: cobrado de celular)"]:
          +::alta                                                        
      265    F7["F7 🟠 NV A45/A46"]:::alta
      266    F8["F8 🟡 queda sem retorno"]:::mediaalta
      267    F10["F10 🟡 menu congestionado"]:::mediaalta
     ...
      278    F4 -.- ac5
      279    F2 -.- ef1
      280    F5 -.- bs4
      281 +  F5 -.- bs8b                                                 
      282    F6 -.- ac2
      283    F7 -.- ac3
      284    F10 -.- fs3
     ...
      294    V1 -.- fs5
      295    V2 -.- fs1
      296    V3 -.- fs7
      297 +  V3 -.- bs7                                                  
      298  ```
      299 
      300  ---
     ...
      302  ## 4. Leitura conceitual por etapa
      303 
      304  ### E1 — Gatilho em casa (pré-serviço)
      270 -A falha nasce **fora da CAIXA e antes da ligação**. A CTPS Dig
          -ital, ponto de contato do MTE (⤴), mostra a parcela como "emit
          -ida". Enquanto isso, nos Processos de Suporte, o lote semanal 
          -ainda não foi liquidado ou o banco terceiro (`A28`) rejeitou o
          - crédito. O status visível é verdadeiro para o MTE e enganoso 
          -para o cidadão (**◐ V2**). O cidadão leva para o 0800 um probl
          -ema cuja causa está do outro lado da Linha de Interação Intern
          -a (**F4** 🟠). O gatilho temporal confirmado são os 30 dias se
          -m crédito. Os desvios **DV1** (notificação por divergência no 
          -eSocial, **F2** 🔴) e **DV2** (CAIXA Tem travado por falha na 
          -selfie, **F5** 🟠) começam aqui.                              
      305 +A falha nasce **fora da CAIXA e antes da ligação**. A CTPS Dig
          +ital (`A12`), ponto de contato do MTE (⤴), mostra a parcela co
          +mo "emitida". Enquanto isso, nos Processos de Suporte, o lote 
          +semanal ainda não foi liquidado ou o banco terceiro (`A28`) re
          +jeitou o crédito. O status visível é verdadeiro para o MTE e e
          +nganoso para o cidadão (**◐ V2**). A tela "emitida" é a única 
          +prova que o cidadão leva para a ligação, e foi emitida por out
          +ra instituição. O cidadão leva para o 0800 um problema cuja ca
          +usa está do outro lado da Linha de Interação Interna (**F4**  
          +🟠). A cadeia de Suporte é `A33` → `A21` → `A29` → CAIXA, sem 
          +ligação direta entre a Dataprev e a CAIXA. O gatilho temporal 
          +confirmado são os 30 dias sem crédito. Os desvios **DV1** (not
          +ificação por divergência no eSocial, **F2** 🔴) e **DV2** (CAI
          +XA Tem travado por falha na selfie, **F5** 🟠) começam aqui.  
      306 
      307  ### E2 — Discagem e saudação
      273 -O cidadão escolhe o 0800 da CAIXA mesmo quando o assunto é do 
          -MTE, porque o 158 é cobrado quando se liga de celular (**F6** 
          -🟠). O Frontstage é só a voz gravada. Esta é a primeira etapa 
          -em que a linha "Prova que o cidadão leva" fica **vazia** (∅). 
          -No Suporte, o contrato histórico remunerava a chamada na URA s
          -em um item separado para atendimento humano. O v3 trata isso c
          -omo hipótese de incentivo à contenção (~), que reaparece em F1
          -0. **NV `A46`:** o canal de voz exclui a pessoa surda (**F7**)
          -.                                                             
      308 +O cidadão escolhe o 0800 da CAIXA mesmo quando o assunto é do 
          +MTE, porque o 158 (`A10`) é cobrado quando se liga de celular 
          +(**F6** 🟠). O 158 não aparece no Frontstage desta etapa, porq
          +ue o cidadão o descarta e não liga para ele. O Frontstage é só
          + a voz gravada da URA (`A06`). Esta é a primeira etapa em que 
          +a linha "Prova que o cidadão leva" fica **vazia** (∅). No Supo
          +rte, o contrato histórico remunerava a chamada na URA sem um i
          +tem separado para atendimento humano. O v3 trata isso como hip
          +ótese de incentivo à contenção (~), que reaparece em F10. **NV
          + `A46`:** o canal de voz exclui a pessoa surda (**F7**).      
      309 
      310  ### E3 — Menu da URA
      276 -A árvore de opções é **compartilhada entre vários programas**,
          - e o cidadão precisa traduzir "minha parcela não caiu" para a 
          -classificação da CAIXA (**F10** 🟡). Só a opção 2 está confirm
          -ada. O restante da árvore é ?, o que justifica a borda traceja
          -da no Mermaid. A manutenção da árvore pelo `A84` fica em Supor
          -te (D7).                                                      
      311 +A árvore de opções é **compartilhada entre vários programas**,
          + e o cidadão precisa traduzir "minha parcela não caiu" para a 
          +classificação da CAIXA (**F10** 🟡). Só a opção 2 está confirm
          +ada. O restante da árvore é ?, o que justifica a borda traceja
          +da no Mermaid. O roteamento por programa (`A50`) fica no Backs
          +tage, e a manutenção da árvore pelo `A84` fica em Suporte (D7)
          +.                                                             
      312 
      313  ### E4 — Identificação
      314  É o único ponto do cenário principal em que o Backstage da CAI
           XA consulta um sistema externo em tempo real: o **batimento co
           m a Receita Federal**. Quando há divergência, o resultado é o
           bloqueio preventivo, e a URA não oferece como desbloquear (**D
           V2**, **F5** 🟠). A exigência de dados antes de chegar ao huma
           no pode conflitar com o art. 8º, parágrafo único, do Dec. 13.1
           35/2026 (texto ✓; aplicação ao 0207 ~).
      315 
      316  ### E5 — Consulta automatizada
      282 -É o centro do diagnóstico. A locução sugere uma consulta ao vi
          -vo (**◐ V1**), mas o Backstage só **lê o último lote**. A URA 
          -confirma o "emitido" sem conseguir explicar por que o crédito 
          -não chegou (**F4** 🟠). Se houve devolução pelo `A28`, o bluep
          -rint não sabe dizer se o sistema vai reenviar sozinho ou se o 
          -cidadão precisa agir (**⬚ L2**). Também não há protocolo verif
          -icado (**⬚ L3**). O cidadão sai da etapa sem resposta e sem pr
          -ova, e pede um atendente humano.                              
      317 +É o centro do diagnóstico. A locução sugere uma consulta ao vi
          +vo (**◐ V1**), mas o Backstage só **lê o último lote**. A ausê
          +ncia de seta entre a Dataprev (`A21`) e a CAIXA mostra por que
          + a URA não sabe a causa do problema. A URA confirma o "emitido
          +" sem conseguir explicar por que o crédito não chegou (**F4** 
          +🟠). Se houve devolução pelo `A28`, o blueprint não sabe dizer
          + se o sistema vai reenviar sozinho ou se o cidadão precisa agi
          +r (**⬚ L2**). Essa decisão cabe à CAIXA, não ao banco terceiro
          +. Também não há protocolo verificado (**⬚ L3**). O cidadão sai
          + da etapa sem resposta e sem prova, e pede um atendente humano
          +.                                                             
      318 
      319  ### E6 — Fila para humano
      285 -Aqui fica o primeiro ponto de espera, **W1** ⏳. O decreto exi
          -ge até 20 s para 80% das chamadas e até 5 min para as demais. 
          -O tempo real é desconhecido (?). Pelo expediente confirmado, f
          -icam **18 h por semana sem atendimento humano** em relação ao 
          -mínimo do decreto (**F11** ⚪). A queda da ligação sem retorno
          - joga o cidadão de volta à E2 (**F8** 🟡). A fila disputa capa
          -cidade com o Abono e outros programas (**F10** 🟡).           
      320 +Aqui fica o primeiro ponto de espera, **W1** ⏳. O cidadão per
          +cebe só a espera em linha. O DAC (`A50`), que distribui a cham
          +ada entre as posições do `A20`, fica no Backstage. O decreto e
          +xige até 20 s para 80% das chamadas e até 5 min para as demais
          +. O tempo real é desconhecido (?). Pelo expediente confirmado,
          + ficam **18 h por semana sem atendimento humano** em relação a
          +o mínimo do decreto (**F11** ⚪). A queda da ligação sem retor
          +no joga o cidadão de volta à E2 (**F8** 🟡). A fila disputa ca
          +pacidade com o Abono e outros programas (**F10** 🟡). Os contr
          +atos multisites do `A20`, em Suporte, moldam essa operação.   
      321 
      322  ### E7 — Atendimento N1
      288 -A voz é da CAIXA, mas quem atende é um funcionário terceirizad
          -o, sem acesso de escrita e sem competência sobre o mérito (**◐
          - V3**). O cidadão repete o que já tinha digitado na URA (**F9*
          -* ⚪), uma quebra de contexto **dentro** do próprio Backstage.
          - O atendente só pode consultar e redirecionar verbalmente para
          - um ponto ⤴ do MTE, sem transferência assistida nem protocolo 
          -comum (**F1** 🔴). Abaixo dele há uma lacuna: não se sabe se e
          -xiste N2 (**⬚ L1**). A única saída institucional verificada é 
          -o SIRCA, que fica em Suporte.                                 
      323 +O `A07` aparece nas duas camadas. No Frontstage está a voz que
          + fala em nome da CAIXA. No Backstage, o mesmo funcionário terc
          +eirizado consulta o sistema sem acesso de escrita e sem compet
          +ência sobre o mérito (**◐ V3**). O cidadão repete o que já tin
          +ha digitado na URA (**F9** ⚪), uma quebra de contexto **dentr
          +o** do próprio Backstage. Os scripts e a monitoria do `A20` ta
          +mbém são operação de Backstage, e só os contratos ficam em Sup
          +orte. O atendente só pode consultar e redirecionar verbalmente
          + para um ponto ⤴ do MTE, sem transferência assistida nem proto
          +colo comum (**F1** 🔴). Abaixo dele há uma lacuna: não se sabe
          + se existe N2 (**⬚ L1**). A única saída institucional verifica
          +da é o SIRCA, que fica em Suporte com o MTE (`A29`).          
      324 
      325  ### E8 — Desfecho ou recontato (pós-serviço)
      291 -Há quatro saídas: receber o crédito, ir à agência, acionar o M
          -TE ou o empregador, ou **ligar de novo**. As três últimas pass
          -am por **W2** ⏳, porque toda correção depende do próximo lote
          -. A quarta fecha o laço E8 → E2 (*failure demand*) e soma **W3
          -** ⏳ contra o prazo de 120 dias (**F3** 🔴). Os canais de rec
          -lamação devolvem o cidadão ao próprio 0800 (**F12** ⚪), e ess
          -e vaivém deixa espaço para golpistas (`A44`). Só nesta etapa a
          -parece uma prova que o cidadão pode guardar, e ela vem quase s
          -empre de canais de escalada, não da URA.                      
      326 +Há quatro saídas: receber o crédito, ir à agência (`A15`), aci
          +onar o MTE pelo 158 (`A10` ⤴) ou pelo Facilita, ou **ligar de 
          +novo**. A agência **resolve** o desbloqueio cadastral do DV2 n
          +o Backstage. A URA não resolveu isso na E4, mas a solução exig
          +e que o cidadão vá até lá: ela existe, só que fora do canal po
          +r onde ele entrou. As saídas pelo MTE passam por **W2** ⏳, po
          +rque toda correção depende do próximo lote. A última saída fec
          +ha o laço E8 → E2 (*failure demand*) e soma **W3** ⏳ contra o
          + prazo de 120 dias (**F3** 🔴). Os canais de reclamação devolv
          +em o cidadão ao próprio 0800 (**F12** ⚪), e esse vaivém deixa
          + espaço para golpistas (`A44`). Só nesta etapa aparece uma pro
          +va que o cidadão pode guardar, e ela vem quase sempre de canai
          +s de escalada, não da URA.                                    
      327 
      328  ### Síntese
      329  O blueprint mostra quatro padrões estruturais:
     ...
      349  | Processos de Suporte | (d), a parte externa à CAIXA, e (e) |
      350  | Fail points | (g) e Seção 5 |
      351 
      317 -**Exceção pela decisão D1:** os elementos do MTE, da Dataprev,
          - da Receita Federal e do `A28` que o v3 coloca no Backstage (S
          -eção 2, linha "Backstage", E1, E5 e E8) foram **movidos para P
          -rocessos de Suporte**. Os elementos ⤴ (`A12`, `A10`, Facilita,
          - `A11/63`, `A56/57`) continuam no Frontstage, marcados como ex
          -ternos.                                                       
      352 +**Exceções pelas decisões D1 e D13–D23:**                     
      353 +- Os elementos do MTE, da Dataprev, da Receita Federal e do `A
          +28` que o v3 coloca no Backstage (Seção 2, linha "Backstage", 
          +E1, E5 e E8) foram **movidos para Processos de Suporte**.     
      354 +- Os elementos ⤴ (`A12`, `A10`, Facilita, `A11/63`, `A56/57`) 
          +continuam no Frontstage, marcados como externos.              
      355 +- A fila DAC (`A50`), que o v3 coloca no Frontstage da E6, foi
          + **movida para o Backstage** (D17).                           
      356 +- Os scripts e a monitoria do `A20`, que o v3 coloca em Suport
          +e na E7, foram **movidos para o Backstage**. Em Suporte ficam 
          +só os contratos (D16).                                        
      357 +- O desbloqueio cadastral na agência, que vem de E8(a)(2) no v
          +3, foi registrado no **Backstage da E8** (D22).               
      358 
      359  ### 5.2 Marcadores
      360 
     ...
      384  | ⬚ L2 | E1(d), E5(d); Seção 4 (Visibilidade, caso 2); Seção 6
           , item 4 | `AUD13` |
      385  | ⬚ L3 | E5(b), E7(b); Seção 6, item 2 | Ref. 8, 38 |
      386  | DV1 | E1(a) gatilho (3), E1(d) | Ref. 15, 39 |
      347 -| DV2 | E1(a) gatilho (4), E4(d) | Ref. 1, 34 |               
      387 +| DV2 | E1(a) gatilho (4), E4(d), E8(a)(2) | Ref. 1, 34 |     
      388  | 18 h/semana (W1) | Cálculo deste documento a partir de E6(c)
            ✓ e E6(f) ✓ | Ref. 4, 7 |
      389 
      390  ### 5.3 O que este documento acrescenta ao v3
      391 
      392  1. **Reclassificação das camadas pela decisão D1.** Os element
           os externos à CAIXA saíram do Backstage e foram para Processos
            de Suporte, e o marcador ⤴ passou a indicar os pontos de cont
           ato do MTE.
      353 -2. **Pontos de espera W1–W3**, incluindo o cálculo das 18 h se
          -manais sem humano.                                            
      354 -3. **Linha "Prova que o cidadão leva"**, com o vazio (∅) regis
          -trado como achado em E2–E7.                                   
      355 -4. **Marcador ◐**, que separa a visibilidade enganosa dos fail
          - points.                                                      
      356 -5. **Correção da atribuição metodológica** (Seção 1.1).       
      393 +2. **Posição de cada ator nas camadas** (Seção 1.4, D13–D23). 
          +Inclui atores em duas camadas (`A07`, `A20`, `A12`, `A15`) e a
          + lacuna L2 separada do `A28`, que a origina.                  
      394 +3. **Pontos de espera W1–W3**, incluindo o cálculo das 18 h se
          +manais sem humano.                                            
      395 +4. **Linha "Prova que o cidadão leva"**, com o vazio (∅) regis
          +trado como achado em E2–E7.                                   
      396 +5. **Marcador ◐**, que separa a visibilidade enganosa dos fail
          + points.                                                      
      397 +6. **Correção da atribuição metodológica** (Seção 1.1).       

⏺ Gravei de novo o arquivo inteiro. Ele tinha sido renomeado para
  C_blueprint_asis.md, que é o nome que o enunciado exige, então as oito
  mudanças foram para esse arquivo e não existe mais um
  D_service_blueprint_asis.md. Mantive o cabeçalho que você escreveu sobre a
  troca de nome. O diagrama Mermaid continua sem validação, porque a ferramenta
  de renderização foi bloqueada antes.

  O que mudou no arquivo:
  1. Nova Seção 1.4, "Atores por camada", e as decisões D13 a D23 acrescentadas
     à tabela 1.2.
  2. Título da raia Backstage agora é "Backstage (A32 CAIXA + A20/A84)".
  3. E6: no Frontstage, a célula passou a dizer "Espera em linha para
     atendimento humano". O DAC (A50) foi para o Backstage, na matriz e no
     Mermaid.
  4. E7: os scripts e a monitoria do A20 passaram para o Backstage. Em Processos
     de Suporte ficaram só os contratos.
  5. E1: a Dataprev aparece como A21, na cadeia A33 → A21 → A29.
  6. Mermaid: entrou a seta A28 → ⬚ L2, rotulada "devolução do crédito".
  7. E8: o desbloqueio cadastral feito na agência (A15) entrou no Backstage,
     ligado ao DV2 e ao F5.
  8. F6: a anotação passou a ser "158 descartado: cobrado de celular".

  Também ajustei outros trechos para ficarem coerentes com essas mudanças: a
  leitura conceitual de E1, E2, E5, E6, E7 e E8, as tabelas V3, L2 e DV2, as
  exceções na Seção 5.1 e o item 2 da Seção 5.3. No cabeçalho, acrescentei que
  as perguntas Q14–Q24 do grill-me definem a camada de cada ator.

  Ainda falta resolver duas coisas:
  - C_grill_transcript.md: a última exportação foi feita antes das perguntas
    Q14–Q24. Para o registro ficar completo, rode /export C_grill_transcript.md
    de novo e confirme a substituição do arquivo.
  - D_diagrama_asis.md: não mexi nele. Ele não contradiz as decisões novas, mas
    o cabeçalho ainda cita só Q1–Q13.

✻ Sautéed for 3m 9s · done 20:14