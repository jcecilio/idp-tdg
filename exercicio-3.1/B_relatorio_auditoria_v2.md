# Auditoria v2 — Diagnóstico AS-IS do Seguro-Desemprego pela URA da CAIXA

**Assistente 2 (auditor):** Claude (Anthropic, modelo Opus 5.5), via Claude Code, com busca na web.
**Objeto:** `B_relatorio_assistente_v2.md`, produzido pelo assistente 1 (Gemini).
**Base de comparação:** `B_relatorio_auditoria_v1.md` (AUD01–AUD22) e `B_relatorio_assistente_v1.md`.
**Data:** 20/12/2026.

**Prompt usado (modelo do tutorial):**

> Esta é a v2 de uma pesquisa que você auditou (audit_v1). Faça uma SEGUNDA auditoria verificando: (a) se cada falha do audit_v1 foi de fato endereçada, (b) se a v2 introduziu falhas novas, (c) se restam pontos abertos. Continue rigoroso — não amenize por gentileza.

**Método.**
1. Para cada AUD, conferi se a mudança declarada na tabela da seção 0 da v2 **aparece de fato no texto**, e não só na tabela.
2. Conferi todos os IDs de atores citados pela v2 contra o `C_mapa_atores.md` do 2.1.
3. Comparei as referências da v1 e da v2, para achar fontes que sumiram.

**Legenda:**
- **Resolvida:** a mudança está no texto e resolve a falha.
- **Parcial:** a mudança existe, mas deixa um problema.
- **Pendente aceita:** a v2 marcou como pendente (opção c) com justificativa suficiente.
- **Não resolvida:** a mudança declarada não aparece.

---

## 1. Resumo

A v2 é uma revisão real. A seção 0 trata as **22 falhas, uma a uma**, e o texto tem mais de 180 marcas `[AUDxx]`, que deixam rastrear cada mudança. Três avanços merecem destaque:
- o fail point contratual foi rebaixado de fato para hipótese (AUD01 e AUD02);
- o Mapa de Atores foi incorporado com IDs corretos (AUD16);
- a lista de fail points passou a ter um critério de ordenação explícito (AUD22).

**Balanço das 22 falhas da audit_v1:**

| Situação | Quantidade | Falhas |
|---|---:|---|
| Resolvida | 15 | AUD01, 02, 03, 04, 06, 09, 10, 11, 15, 16, 18, 19, 20, 21, 22 |
| Pendente aceita | 2 | AUD13, AUD14 |
| Parcial | 5 | AUD05, 07, 08, 12, 17 |
| Não resolvida | 0 | — |

Além disso, a v2 **introduziu 7 falhas novas** (AUD2-01 a AUD2-07). A mais séria é a **perda de referências** que sustentavam afirmações mantidas no texto (AUD2-02).

**Verificação do Mapa de Atores (positiva).** Todos os IDs citados pela v2 existem no mapa do 2.1, com o papel correto. Alguns exemplos:
- A06, URA 0800 726 0207;
- A07, atendente CAIXA;
- A14/91, CAIXA Tem e Poupança Social Digital;
- A45, idoso ou com baixo letramento;
- A46, pessoa surda;
- A47, WhatsApp CAIXA;
- A48/A49, motor de regras e antifraude;
- A50, roteamento;
- A53, INSS no defeso legado;
- A62/08, Libras e videochamada;
- A84, fornecedores de tecnologia da URA;
- A94, vozes ausentes.

As referências à "RACI linhas 0 e 10" e às hipóteses H1, H1b, H1c e H2 também estão no mapa. Por fim, é verdade que o MPA (A52) ficou fora do mapa por decisão de recorte (Q7) e que a Receita Federal não aparece nele.

---

## 2. (a) As falhas da audit_v1 foram de fato endereçadas?

| AUD | Decisão na v2 | Verificação no texto | Situação |
|---|---|---|---|
| AUD01 | (a) | O fail point contratual virou o nº 10, com `[CONFIRMADO como dado histórico]` + `[INFERIDO]`. O resumo, a E6 e a seção 5 falam em "contrato histórico… vigente até 05/04/2026". | Resolvida |
| AUD02 | (a) | A E2(e) registra a leitura alternativa: o item URA pode remunerar a chamada inteira, e as centrais são pagas pela CAIXA. O nexo virou "hipótese". | Resolvida |
| AUD03 | (a) | O bloco B1 traz os R$ 3 bilhões e o prazo de 60 dias. O número 101.248 virou `[NÃO VERIFICADO em portal oficial do TCU]`, e o PDF do Poder360 ganhou referência própria (ref. 17), rotulada como "não oficial". | Resolvida (ver AUD2-05) |
| AUD04 | (a) | A "tensão regulatória" virou `[INFERIDO]`, com o contra-argumento da Lei 13.460/2017, na E2, na E6 e no fail point 11. | Resolvida |
| AUD05 | (a) | Os números de 2025 foram ligados à ref. 1 (Termo de Referência no PNCP). | **Parcial:** o rótulo continua `[CONFIRMADO]` sem página nem tabela do documento. A própria seção 6 (item 8) admite que a paginação ainda precisa ser conferida. Enquanto não houver página, o rótulo honesto é `[CONFIRMADO na fonte declarada, página a conferir]` ou `[NÃO VERIFICADO]`. |
| AUD06 | (a) | Na E5 ficou "tecnologia de voz `[NÃO VERIFICADO]`". | Resolvida |
| AUD07 | (a) | Os relatos isolados foram reclassificados. | **Parcial:** a v2 criou um rótulo híbrido, `[CONFIRMADO como relato isolado]` e `[CONFIRMADO como relato qualitativo]`, que começa com "CONFIRMADO" e mantém a leitura inflada que a AUD07 criticava (ver AUD2-01). |
| AUD08 | (a) | As referências foram desagrupadas (32 itens individuais). | **Parcial:** o desagrupamento veio com a **exclusão** de fontes (ver AUD2-02). O Tema 1136 do STJ e a NT SEI 558/2026 continuam apoiados só em fontes secundárias (Jornal do Brasil e Caltrab), sem o acórdão do STJ nem a nota técnica. |
| AUD09 | (a) | O Decreto 13.135/2026 e a LGPD agora apontam para o Planalto (refs. 7 e 9). | Resolvida (ver AUD2-04) |
| AUD10 | (a) | O 158 agora aponta para a página do MTE (ref. 19). A Cáritas ficou só como relato do defeso. | Resolvida |
| AUD11 | (a) | A E3(d) apresenta as duas explicações concorrentes para o tamanho da árvore. | Resolvida |
| AUD12 | (a) | A E1(d) descreve o motor da Dataprev (A48/A49) gerando a notificação exibida na CTD (A12). | **Parcial:** a nova descrição vem como `[CONFIRMADO]` **sem nenhuma referência**. Nenhuma das 32 fontes descreve o processo de notificação. O prazo de resposta do cidadão, central para a AUD12, foi para a seção 6, o que é correto. |
| AUD13 | (c) | Pendente, levado à seção 6 (item 4) como pergunta para LAI. | Pendente aceita |
| AUD14 | (c) | Pendente, levado à seção 6 (item 3) e à Linha de Interação Interna. | Pendente aceita |
| AUD15 | (a) | A validação no CAIXA Tem entrou na E1, na E8 e no fail point 5, como `[INFERIDO]`, com o rito `[NÃO VERIFICADO]`. | Resolvida |
| AUD16 | (a) | Os IDs do mapa foram incorporados, e há uma subseção de contradições e convergências. IDs conferidos e corretos. | Resolvida |
| AUD17 | (a) | Entraram a LBI e o Estatuto da Pessoa Idosa, o fail point 7 (A45/A46) e a descrição do 0800 726 2492 e de A62/08. | **Parcial:** a LBI aparece sem nenhum artigo. Faltam o art. 9º (atendimento prioritário) e o art. 63 e seguintes (acessibilidade na comunicação). A descrição "operada em texto/TTY" e a "videochamada com intérpretes de Libras" não têm fonte (ver AUD2-03). |
| AUD18 | (a) | WhatsApp (A47), chat e notificações push e e-mail da CTD entraram na E1 e na E8, com a cobertura `[NÃO VERIFICADO]`. | Resolvida |
| AUD19 | (a) | O protocolo foi destacado na E5 e na E7 e virou a pergunta 2 da seção 6. | Resolvida |
| AUD20 | (a) | A queda da ligação entrou na E6, na E7 e no fail point 8, como `[INFERIDO]`. | Resolvida |
| AUD21 | (a) | A repetição de dados entrou na E7, no fail point 9 e na Linha de Interação Interna. | Resolvida |
| AUD22 | (a) | O critério "gravidade × alcance em A01" foi declarado, e a lista foi separada em Bloco A e Bloco B. | Resolvida |

---

## 3. (b) Falhas novas introduzidas pela v2

**AUD2-01. Rótulo híbrido fora do esquema de evidência (Média).**
- **Trechos:** "`[CONFIRMADO como relato isolado / NÃO VERIFICADO como árvore vigente em dez/2026]`" (E3) e "`[CONFIRMADO como relato qualitativo]`" (E1, E4, E5, E8).
- **Justificativa:** o prompt original define três rótulos: CONFIRMADO, INFERIDO e NÃO VERIFICADO. O rótulo híbrido é ambíguo. Quem lê só a primeira palavra, ou quem conta os rótulos de forma automática, continua vendo "CONFIRMADO". Para relatos, a forma correta é `[INFERIDO, a partir de relatos]` ou `[NÃO VERIFICADO]`, e o tipo de fonte vai no texto.

**AUD2-02. Fontes retiradas, afirmações órfãs (Alta).**
- **Justificativa:** ao desagrupar as referências, a v2 eliminou fontes que a v1 citava. As afirmações que dependiam delas continuam no texto:
  - **Resolução CODEFAT 957/2022:** é a norma mais citada do documento (arts. 4º, 10–12, 27, 39–42, 46 e 64), mas o PDF do Portal do FAT que estava na v1 sumiu. A ref. 21 aponta só para as páginas de 2023 e de 2026.
  - **Dataprev:** a "Infraestrutura Nacional de Dados (IND)" e a integração do Seguro-Desemprego e do CAGED ao eSocial (E1, itens d e e) perderam as fontes da Dataprev.
  - **CGU:** a "fiscalização pela CGU (A40)" (E8) perdeu o relatório de auditoria interna da CGU.
  - **Menu da URA:** Oficina da Net, Folha BV, Contábeis e Sindesv-DF (caminhos de menu e SMS do FGTS) saíram, mas a E3 continua citando "Oficina da Net, Contábeis".

  Desagrupar devia ter significado numerar cada fonte separadamente, e não apagar fontes.

**AUD2-03. Afirmações novas sem fonte (Média).**
- **Trechos:**
  - "linha apartada **0800 726 2492** (24h/7d, **operada em texto/TTY**)" e "**videochamada com intérpretes de Libras (A62/08)**" (E2);
  - "exige validação cadastral/facial no app" (E1);
  - "geram notificação automática de suspensão/pendência … `[CONFIRMADO]`" (E1).
- **Justificativa:** são exatamente as correções pedidas nas AUD12, AUD15 e AUD17, mas entraram sem referência. No caso de A62/08, a fonte poderia ser o próprio Mapa de Atores (ref. 32), que traz o ator. A v2 precisa citá-lo e manter o rótulo que o mapa dá ao ator.

**AUD2-04. Artigos do Decreto 13.135/2026 apresentados como "texto oficial" sem citação literal (Média).**
- **Trechos:** "art. 14, § 1º", "art. 14, § 3º", "art. 15, I e § 2º", "art. 6º, II", "art. 19", "art. 1º, parágrafo único, II" e "art. 10".
- **Justificativa:** na v1, essa numeração vinha de análise secundária. A v2 passou a atribuí-la ao "texto oficial no Planalto", mas só transcreve literalmente o art. 8º, parágrafo único. A auditoria confirmou em fontes de imprensa os **conteúdos**: atendimento humano das 8h às 20h todos os dias, 80% das chamadas em 20 segundos e as demais em até 5 minutos, e vigência a partir de 02/11/2026. Mas **não confirmou a numeração dos artigos**. Como a numeração sustenta os fail points 8, 9 e 11, a v3 deve transcrever ao menos os trechos dos arts. 1º, 14 e 15, ou rebaixar a numeração para `[NÃO VERIFICADO]`.

**AUD2-05. Gravidade rotulada como "confirmada" (Baixa).**
- **Trechos:** Bloco B, linha B1, "Crítica / Alta (no recorte A03) `[CONFIRMADO]`"; e a classificação de gravidade do fail point 1, "Crítica".
- **Justificativa:** gravidade e frequência são julgamentos do pesquisador. Elas podem se apoiar em fatos confirmados, mas o julgamento em si é sempre `[INFERIDO]`. Misturar as duas coisas reintroduz, em pequena escala, o problema da AUD07.

**AUD2-06. Caracterização-síntese como fato (Baixa).**
- **Trecho:** resumo executivo, "opera como **porta de triagem** sobre uma política institucionalmente fragmentada `[CONFIRMADO]`".
- **Justificativa:** "porta de triagem" e "fragmentada" são a conclusão analítica do diagnóstico, e não um fato de fonte. O rótulo deve ser `[INFERIDO]`, com remissão às seções que sustentam a conclusão.

**AUD2-07. Rastreabilidade quebrada no nome da auditoria (Baixa).**
- **Trecho:** seção 0, "auditoria (`B_relatorio_auditoria_v1_2.md`)".
- **Justificativa:** o arquivo auditado se chama `B_relatorio_auditoria_v1.md`. Um nome errado na seção que existe justamente para dar rastreabilidade atrapalha quem cruza as versões.

---

## 4. (c) Pontos que continuam abertos

1. **AUD05:** página e tabela exatas dos números de 2025 na ref. 1, ou troca pelo Relatório de Gestão do MTE.
2. **AUD07 e AUD2-01:** esquema de rótulos limpo, só com os três rótulos do prompt.
3. **AUD08 e AUD2-02:** reposição das fontes retiradas, com número próprio, e fonte primária para o Tema 1136 do STJ e para a NT SEI 558/2026.
4. **AUD12 e AUD2-03:** fonte para o processo de notificação automática, ou rebaixamento para `[INFERIDO]`.
5. **AUD17 e AUD2-03:** artigos da LBI e fonte para o 0800 726 2492 (texto/TTY) e para a videochamada em Libras.
6. **AUD2-04:** transcrição dos trechos dos arts. 1º, 14 e 15 do Decreto 13.135/2026.
7. **AUD13 e AUD14 (pendentes aceitas):** continuam válidas como perguntas para LAI. A v3 pode manter essas pendências, mas deve dizer como elas afetam o blueprint. Sem elas, a Linha de Interação Interna da E7 fica desenhada só até o N1.
8. **AUD2-05 a AUD2-07:** ajustes de rótulo e de nome de arquivo.

Para cada ponto, a v3 deve dizer qual item desta auditoria (AUDxx ou AUD2-xx) motivou cada mudança.

---

## 5. Fontes consultadas pela auditoria (acesso em 20/12/2026)

1. `exercicio-2.1/C_mapa_atores.md`: catálogo de atores (A01–A94), RACI (seção 6), hipóteses H1–H2 e recorte Q7.
2. Planalto — Decreto nº 13.135/2026: https://www.planalto.gov.br/ccivil_03/_Ato2023-2026/2026/decreto/d13135.htm
3. Tecnoblog — "SAC terá de atender 80% das chamadas em até 20 segundos": https://tecnoblog.net/noticias/sac-tera-de-atender-80-das-chamadas-em-ate-20-segundos/
4. Movimento Econômico — "Novas regras do SAC exigem atendimento humano e limitam espera a 20 segundos", 03/11/2026: https://movimentoeconomico.com.br/direito/2026/11/03/novas-regras-do-sac-exigem-atendimento-humano-e-limitam-espera-a-20-segundos/
5. Brasil de Fato — "Novas regras do SAC entram em vigor", 02/11/2026: https://www.brasildefato.com.br/2026/11/02/novas-regras-do-sac-entram-em-vigor-com-exigencia-de-atendimento-humano/
6. `B_relatorio_assistente_v1.md`, seção 7 (lista de referências da v1, usada para achar as fontes removidas).
