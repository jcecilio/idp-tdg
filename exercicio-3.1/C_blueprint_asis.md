# Service Blueprint AS-IS — Atendimento ao Seguro-Desemprego pela URA da CAIXA

**Cenário principal:** *"a parcela aparece como emitida na CTPS Digital, mas não foi creditada"*
**Persona:** trabalhador formal (`A01`)
**Organização focal:** CAIXA Econômica Federal (`A32`)
**Data de referência do AS-IS:** dezembro de 2026
**Fonte de evidências:** `B_relatorio_assistente_v3.md` (doravante **v3**). As referências "Ref. N" seguem a numeração da Seção 7 do v3.
**Registro das decisões de modelagem:** `C_grill_transcript.md`. As perguntas Q1–Q13 definem o modelo, e as perguntas Q14–Q24 definem em que camada fica cada ator.
**Diagrama da jornada (Parte D):** `D_diagrama_asis.md`
**Nome do arquivo:** no grill-me (Q13) o nome combinado foi `D_service_blueprint_asis.md`. Ele foi renomeado para `C_blueprint_asis.md`, que é o nome exigido pelo enunciado do exercício 3.1. O conteúdo não mudou.

---

## 1. Nota de método e decisões de modelagem

### 1.1 Atribuição metodológica

Este blueprint usa a técnica proposta por **Shostack** como base. Dela vêm a **linha de visibilidade**, os **fail points (F)**, os **pontos de espera (W)** e a comparação entre **tempo de execução e tempo tolerável** em cada passo (Shostack, 1982; 1984). As outras duas linhas divisórias, a **linha de interação** e a **linha de interação interna**, foram acrescentadas por **Kingman-Brundage (1989)**. A organização em **cinco camadas**, com Evidências Físicas no topo, segue a forma consolidada por **Bitner, Ostrom & Morgan (2008)**. O v3 (Seção 4) atribui as três linhas a "Shostack, 1984". Este documento corrige essa atribuição.

- SHOSTACK, G. L. How to design a service. *European Journal of Marketing*, v. 16, n. 1, p. 49–63, 1982.
- SHOSTACK, G. L. Designing services that deliver. *Harvard Business Review*, v. 62, n. 1, p. 133–139, 1984.
- KINGMAN-BRUNDAGE, J. The ABCs of service system blueprinting. In: BITNER, M. J.; CROSBY, L. A. (eds.). *Designing a winning service strategy*. Chicago: American Marketing Association, 1989. p. 30–33.
- BITNER, M. J.; OSTROM, A. L.; MORGAN, F. N. Service blueprinting: a practical technique for service innovation. *California Management Review*, v. 50, n. 3, p. 66–94, 2008.

### 1.2 Decisões de modelagem

| # | Decisão | Consequência no desenho |
|---|---|---|
| D1 | **A CAIXA é a organização focal.** | O Backstage contém só as ações internas da CAIXA. MTE, Dataprev, Receita Federal e bancos terceiros (`A28`) ficam em **Processos de Suporte**, abaixo da Linha de Interação Interna. A fronteira entre CAIXA e MTE passa a coincidir com essa linha. |
| D2 | **Um cenário principal:** parcela emitida e não creditada. | Os outros motivos de contato aparecem como **desvios**: **DV1**, divergência no eSocial/CNIS (E1/E5), e **DV2**, bloqueio cadastral ou falha na validação facial (E1/E4). |
| D3 | **Persona `A01`.** | `A03` (Seguro-Defeso), o empregado doméstico e `A45`/`A46` (acessibilidade) entram como **notas de variação (NV)**, sem raia própria. |
| D4 | **8 etapas (E1–E8) com laço de volta de E8 para E2.** | E1 é o pré-serviço, E2–E7 são a URA e E8 é o pós-serviço. O laço representa o *failure demand*, isto é, o cidadão que precisa ligar de novo. |
| D5 | **Atribuição metodológica corrigida.** | Ver 1.1. |
| D6 | **Pontos de espera (W) e tempos de referência.** | Há marcadores W na E6, na E8 e no laço. Os tempos de referência vêm de norma ou regra confirmada. Onde o tempo real é desconhecido, a marcação é `?`. |
| D7 | **`A20` (call center) e `A84` (TI da URA) são extensão operacional da CAIXA.** | O `A07` fica no Frontstage. Supervisão, DAC e roteamento ficam no Backstage. Só os **contratos** e a manutenção da plataforma vão para Processos de Suporte. |
| D8 | **Lacunas de bastidor desenhadas como caixas tracejadas.** | **L1**, retaguarda N2 da CAIXA (v3 Seção 6, item 3). **L2**, fluxo após a devolução do crédito por `A28` (item 4). **L3**, protocolo (item 2). |
| D9 | **A evidência é mostrada pela borda do elemento.** | No Mermaid: borda contínua = confirmado, pontilhada = inferido, tracejada = não verificado. Na matriz, os marcadores equivalentes são ✓, ~ e ?. |
| D10 | **Todos os fail points entram, com a numeração do v3.** | Os do caminho principal ficam no fluxo central, os dos desvios nas ramificações e os de variação nas notas. A cor do marcador indica a gravidade. |
| D11 | **Evidências Físicas com critério ampliado.** | Conta como evidência física *qualquer elemento perceptível que o cidadão pode reter ou citar como prova*. A linha **"Prova que o cidadão leva"** fica vazia quando não há prova, e esse vazio é registrado como achado. |
| D12 | **Marcador ◐ de visibilidade enganosa.** | Usado em três casos sobre a Linha de Visibilidade (V1–V3), cada um ligado ao fail point que provoca. |
| D13 | **`A32` fica no Backstage e dá nome à raia.** | No Frontstage, a CAIXA aparece só pelos canais `A06`, `A07` e `A15`. |
| D14 | **`A06` fica só no Frontstage (E2–E5).** | As funções que o cidadão não vê ficam no Backstage com seus próprios atores (`A50`, sistema interno de consulta). |
| D15 | **`A07` aparece nas duas camadas.** | O diálogo fica no Frontstage e a consulta sem acesso de escrita no Backstage. A Linha de Visibilidade passa entre as duas ações dele, no ponto do ◐ V3. |
| D16 | **`A20` tem dois papéis em duas camadas.** | A operação (supervisão, *skill*, scripts e monitoria aplicados) fica no Backstage. Os contratos ficam em Suporte. |
| D17 | **`A50` fica só no Backstage (E3, E6).** | O Frontstage da E6 mostra só a espera em linha. |
| D18 | **`A28` fica em Suporte e a lacuna L2 no Backstage.** | Uma seta liga `A28` → ⬚ L2 atravessando a Linha de Interação Interna. O que fazer depois da devolução é responsabilidade da CAIXA. |
| D19 | **`A29` fica em Suporte.** | Os canais do MTE aparecem no Frontstage com ⤴ e IDs próprios. |
| D20 | **`A21` fica só em Suporte.** | Cadeia `A33` → `A21` → `A29` → Backstage da CAIXA, sem seta direta da Dataprev para a CAIXA. Isso sustenta o ◐ V1. |
| D21 | **`A12` fica no Frontstage ⤴ e em Evidências Físicas.** | A tela "emitida" é a única prova que o cidadão leva em E1, e foi emitida por outra instituição. |
| D22 | **`A15` fica no Frontstage como canal da CAIXA, incluindo as lotéricas.** | O desbloqueio e a regularização cadastral feitos na agência ficam no Backstage da E8, ligados ao DV2. |
| D23 | **`A10` fica no Frontstage ⤴ só na E8.** | Na E2, o 158 aparece só na anotação do F6, como alternativa descartada. |

**Implicação de D1 que não foi decidida explicitamente:** a CTPS Digital (`A12`), o Alô Trabalho 158 (`A10`), a Plataforma Facilita e o SINE (`A11/63`) são pontos de contato do **MTE**, não da CAIXA. Eles aparecem no Frontstage com o marcador **⤴ (contato externo)**. Ficam acima da Linha de Visibilidade, porque o cidadão os vê, mas fora da organização focal. É assim que o blueprint mostra o cidadão atravessando a fronteira entre instituições sem passar por um protocolo comum. As decisões D19, D21 e D23 confirmaram essa regra.

### 1.3 Legenda

| Marcador | Significado |
|---|---|
| ✓ / ~ / ? | Evidência `[CONFIRMADO]` / `[INFERIDO]` / `[NÃO VERIFICADO]`, conforme o v3 |
| **F*n*** | Fail point com a numeração da Seção 5 do v3: F1–F12 no Bloco A, FB1–FB2 no Bloco B |
| 🔴 🟠 🟡 ⚪ | Gravidade do fail point (v3, Seção 5, julgamento analítico `[INFERIDO]`): Crítica / Alta / Média–Alta / Média |
| **W*n*** ⏳ | Ponto de espera, com o tempo de referência e o tempo real |
| **◐ V*n*** | Visibilidade enganosa: o que o cidadão vê dá uma ideia errada do que acontece no bastidor |
| **⬚ L*n*** | Lacuna de bastidor `[NÃO VERIFICADO]`, desenhada como caixa tracejada |
| **⤴** | Ponto de contato de outra organização (MTE), fora da CAIXA |
| **DV*n*** | Desvio do cenário principal |
| **NV** | Nota de variação para outros públicos |
| ∅ | Ausência de prova. O vazio é o achado. |

### 1.4 Atores por camada

| ID | Ator | Camada | Etapas | Observação |
|---|---|---|---|---|
| `A32` | CAIXA | **Backstage**, dando nome à raia | E1–E8 | Aparece no Frontstage só pelos canais `A06`, `A07` e `A15` (D13) |
| `A06` | URA CAIXA Cidadão | **Frontstage** | E2–E5 | Só a interface (D14) |
| `A07` | Atendente N1 | **Frontstage** e **Backstage** | E7 | O diálogo é visível, a consulta sem escrita não é. ◐ V3 entre as duas (D15) |
| `A20` | Empresas de call center | **Backstage** (operação) e **Suporte** (contratos) | E6–E7 | D16 |
| `A50` | Roteamento / DAC | **Backstage** | E3, E6 | D17 |
| `A28` | Bancos terceiros | **Suporte** | E1, E5 | → ⬚ L2 no Backstage (D18) |
| `A29` | MTE | **Suporte** | E1, E5, E7, E8 | Canais no Frontstage com ⤴ (D19) |
| `A21` | Dataprev | **Suporte** | E1 | Sem seta direta para a CAIXA (D20) |
| `A12` | CTPS Digital | **Frontstage ⤴** e **Evidências Físicas** | E1, E8 | Tela "emitida" (D21) |
| `A15` | Agência, ATM e lotérica | **Frontstage**, com ação no **Backstage** | E8 | Desbloqueio cadastral no Backstage (D22) |
| `A10` | Alô Trabalho 158 | **Frontstage ⤴** | E8 | Na E2, só na anotação do F6 (D23) |

---

## 2. Matriz do blueprint (etapas × camadas)

As linhas horizontais em **═** representam as três linhas divisórias.

| Camada | **E1** Gatilho em casa | **E2** Discagem e saudação | **E3** Menu da URA | **E4** Identificação | **E5** Consulta automatizada | **E6** Fila para humano | **E7** Atendimento N1 | **E8** Desfecho ou recontato |
|---|---|---|---|---|---|---|---|---|
| **Evidências Físicas** | Tela, push e e-mail da CTPS Digital (`A12`) com "parcela emitida" ✓; extrato zerado ou CAIXA Tem sem saldo ~; guia SD/CD ✓; 0800 divulgado nos apps ✓ | Tom de chamada; saudação gravada "CAIXA Cidadão" ✓ (texto literal ?) | Locução das opções: opção 2 "Programas Sociais" ✓; opções 1, 5 e 9→1 ?; tons DTMF ~ | Pedido de CPF/PIS/NIS por voz ✓ | Locução de status da parcela ✓ (voz gravada ou sintética ?) | Música e avisos gravados ~; aviso de fora do expediente ✓; tempo estimado de espera ? | Voz do atendente N1 ✓; instrução verbal "procure o MTE, o 158, o Facilita, o SINE ou a agência" ~ | Extrato ou crédito no CAIXA Tem ✓; comprovante de saque ✓; protocolo do Facilita ✓; resposta padrão no Reclame Aqui ✓ |
| ↳ *Prova que o cidadão leva* | Print da tela "emitida" (`A12`), prova de outra instituição, o MTE | ∅ | ∅ | ∅ | ∅ — protocolo ou SMS ? **⬚ L3** | ∅ | Protocolo falado ? **⬚ L3** | Só nos canais de escalada (Ouvidoria, Procon, Facilita) |
| **Ações do Cidadão (`A01`)** | Passam os 30 dias sem crédito ✓; vê "emitida" sem dinheiro na conta ~; testa apps ou WhatsApp e decide ligar ~ | Disca 0800 726 0207, gratuito de fixo e celular ✓ | Escuta as opções e digita, procurando "Seguro-Desemprego" ou "atendente" ~ | Digita CPF ou PIS ✓ | Ouve "parcela emitida/paga" sem saber a causa; pede humano ~ | Aguarda; a ligação pode cair; desiste ou tenta em outro horário ~ | Repete CPF e o relato ~; anota que deve "procurar o MTE ou a agência" ~ | Espera a próxima terça-feira de lote, vai à agência, aciona o MTE ou o empregador, reclama ou **liga de novo (→ E2)** ~ |
| **═ Linha de Interação ═** | | | | | | | | |
| **Frontstage** | CAIXA Tem e CAIXA Trabalhador (`A14/91`) ✓; WhatsApp CAIXA (`A47`) ✓ (cobertura do Seguro-Desemprego ?); **⤴** CTPS Digital (`A12`, MTE) ✓ | URA CAIXA Cidadão (`A06`, 24h por dia) ✓ | Árvore da URA (`A06`) compartilhada entre PIS, Seguro-Desemprego, FGTS, Cartão e Programas Sociais ✓ | Captura de dígitos ou voz da URA (`A06`) ~ | Locução automatizada (`A06`) ✓ | Espera em linha para atendimento humano ~; humano de segunda a sexta das 8h às 21h e aos sábados das 10h às 16h ✓ | Atendente N1 (`A07`), terceirizado (`A20`), falando como CAIXA ✓ | Agência, ATM ou lotérica (`A15`) ✓; SAC/Ouvidoria CAIXA (`A09`) ✓; **⤴** 158 (`A10`), Facilita, SINE (`A11/63`), Ouvidoria MTE (`A56/57`) ✓ |
| **═ Linha de Visibilidade ═** | **◐ V2** "emitida" esconde a cadeia bancária | | | | **◐ V1** "aguarde, estamos consultando" esconde que só se lê o último lote | | **◐ V3** a voz "CAIXA" esconde que o `A07` não pode alterar nada | |
| **Backstage (`A32` CAIXA + `A20`/`A84`)** | Recebe o lote semanal ✓; batimento CPF ✓; cascata de pagamento: conta do lote (TED/PIX ao `A28`) → Poupança → Conta Corrente → Poupança Social Digital → saque ✓ | Recepção na rede 0800 e roteamento entre centrais multisites ~ | Roteamento (`A50`) por programa ~ | Consulta à base NIS e ao sistema interno; batimento com a Receita Federal; bloqueio preventivo se houver divergência ✓ | Leitura somente-consulta do **último lote** ✓; não lê a Dataprev em tempo real ~; **⬚ L2** devolução pelo `A28` ? | DAC (`A50`) distribui por *skill* entre as posições do `A20` ~; trava automática fora do horário ~ | `A07` consulta lote, conta e bloqueios ~, **sem acesso de escrita** no MTE ✓; scripts e monitoria do `A20` ~; **⬚ L1** existe N2 interno? ? | Arquivos de retorno CAIXA → MTE ✓; estorno à Conta Suprimento ✓; desbloqueio e regularização cadastral na agência (`A15`) ✓ (DV2); **⬚ L2** reenvio automático? ? |
| **═ Linha de Interação Interna ═** | | | | | | | | |
| **Processos de Suporte (externos + contratos)** | Empregador (`A33`) envia a dispensa pelo eSocial ✓ → Dataprev (`A21`) cruza CNIS e eSocial ✓ → MTE (`A29`) gera o lote semanal ✓; FAT repassa à CAIXA em D-3 úteis ✓; `A28` aceita ou rejeita o crédito ~ | Contrato nº 11/2021 MTE–CAIXA (URA a R$ 0,68, sem item para atendimento humano, vencido em 04/2026) ✓; contrato 2026 (tarifa ?) | Manutenção da árvore e dos scripts pelo `A84` ~ (contrato vigente ?) | Base CPF da Receita Federal ✓; governança LGPD (`A67`) ✓ | Troca de arquivos em lote: MTE (`A29`) → CAIXA semanal; CAIXA → MTE diária e semanal ✓ | Contratos multisites com o `A20` (ex.: Plansul 2021–2024) ✓; contratos 2026 ? | Canal SIRCA, institucional entre CAIXA e MTE (`A29`) ✓; contratos do `A20` que preveem scripts e monitoria ✓ | Análise de recurso ou acerto no MTE (`A29`) → novo lote ✓ (prazo ?); TCU, CGU, BCB, Procon, DPU e Justiça ✓ |
| **Fail points** | **F4** 🟠; DV1 **F2** 🔴; DV2 **F5** 🟠 | **F6** 🟠 (158 descartado: cobrado de celular); **F11** ⚪; NV **F7** 🟠 | **F10** 🟡; NV **F7** 🟠 | DV2 **F5** 🟠; NV **F7** 🟠 | **F4** 🟠; DV1 **F2** 🔴 | **F8** 🟡; **F10** 🟡; **F11** ⚪ | **F1** 🔴; **F9** ⚪; **F8** 🟡; DV1 **F2** 🔴; DV2 **F5** 🟠 | **F1** 🔴; **F3** 🔴; **F12** ⚪; DV2 **F5** 🟠 |
| **Espera e tempos** | Referência: crédito em até 30 dias ✓ (gatilho) | — | — | — | — | **W1** ⏳ | — | **W2** ⏳ · laço **W3** ⏳ |

### 2.1 Pontos de espera e tempos de referência

| Ponto | Etapa | Tempo de referência | Tempo real AS-IS | Leitura |
|---|---|---|---|---|
| **W1** ⏳ Fila para humano | E6 | Dec. nº 13.135/2026: **≤ 20 s para 80%** das chamadas e **≤ 5 min** para as demais; humano **das 8h às 20h todos os dias** ✓ | TME, abandono e quedas: **?** (v3 Seção 6, item 7). Expediente CAIXA: segunda a sexta 8h–21h, sábado 10h–16h, sem domingo ✓ | Das 84 h semanais exigidas pelo decreto (12 h × 7 dias), o expediente da CAIXA cobre 66 h. Ficam **18 h por semana** descobertas: sábado das 8h às 10h e das 16h às 20h, e o domingo inteiro. A conta usa dados confirmados, mas a aplicação do decreto ao 0800 726 0207 é ~ (F11). |
| **W2** ⏳ Próximo lote | E8 | Lote semanal do MTE; pagamento a partir da **1ª terça-feira** depois do lote ✓ | Prazo interno do MTE para acerto no Facilita: **?** (Seção 6, item 5); reenvio após devolução pelo `A28`: **?** (**⬚ L2**) | Cada tentativa de correção custa pelo menos um ciclo semanal ~. NV `A03`: 2ª terça-feira, ou seja, cerca de 2 ciclos ✓. |
| **W3** ⏳ Laço de recontato | E8 → E2 | Prazo legal de **120 dias** (90 para o doméstico) ✓ | Duração e número de ciclos de recontato: **?** | O tempo gasto em recontatos consome o prazo que torna o F3 irreversível. Cada volta soma W1 + W2 ~. |

### 2.2 Visibilidade enganosa (◐)

| Marcador | Etapa | O que o cidadão vê (acima da linha) | O que acontece de fato (abaixo da linha) | Fail point provocado |
|---|---|---|---|---|
| **◐ V1** | E5 | Locução do tipo *"aguarde, estamos consultando"*, que sugere consulta em tempo real ~ | Leitura somente-consulta do **último lote semanal**, sem acesso à Dataprev (`A21`) ✓/~ | **F4** |
| **◐ V2** | E1/E5 | Status **"parcela emitida"** na CTPS Digital (`A12`, ⤴ MTE) ✓ | Cadeia bancária até a 1ª terça-feira, mais a possível devolução pelo `A28`, cujo fluxo posterior é ? (**⬚ L2**) | **F4** |
| **◐ V3** | E7 | Atendente (`A07`) que fala **em nome da CAIXA** ✓ | O mesmo `A07`, funcionário terceirizado (`A20`), consulta o sistema **sem acesso de escrita** e sem competência sobre o mérito ✓ | **F1** |

### 2.3 Lacunas de bastidor (⬚)

| Lacuna | Etapa | Pergunta em aberto (v3 Seção 6) | O que muda no desenho quando for respondida |
|---|---|---|---|
| **⬚ L1** Retaguarda N2 da CAIXA | E7 | Item 3: existe N2 interno para estornos e bloqueios antes do SIRCA? Qual o prazo? | Se existir, surge uma camada interna entre o `A07` e a Linha de Interação Interna. Se não existir, o fluxo sai do N1 direto para o MTE, e o F1 se agrava. |
| **⬚ L2** Fluxo após devolução pelo `A28` | E5, E8 | Item 4: há reenvio automático para a Poupança Social Digital? Em quantos dias? O MTE é notificado? | Define se a ausência de crédito na E5 é passageira (W2 basta) ou exige que o cidadão aja (DV para agência ou MTE). A devolução vem do `A28`, em Suporte, mas o tratamento é da CAIXA (D18). |
| **⬚ L3** Protocolo | E5, E7 | Item 2: a URA ou o N1 geram protocolo? Entregam por SMS? Permite retomar o atendimento? | Se não houver, a linha "Prova que o cidadão leva" fica vazia em E2–E7, e isso explica o F9 e o F12. |

### 2.4 Desvios e notas de variação

| Código | Gatilho | Onde sai do cenário principal | Para onde vai | Fail points |
|---|---|---|---|---|
| **DV1** Divergência no eSocial/CNIS | Empregador (`A33`) envia dados inconsistentes; a Dataprev (`A21`) gera notificação ~ | E1 (notificação na CTPS Digital), E5 (a URA não explica a causa) | E7 → E8: ⤴ Facilita, recurso ou retificação pelo empregador | **F2** 🔴 |
| **DV2** Bloqueio cadastral ou validação facial | Batimento com a Receita Federal ✓; falha de selfie no CAIXA Tem ~ | E1 (CAIXA Tem travado), E4 (bloqueio preventivo) | E7 → E8: agência física (`A15`), onde o desbloqueio é feito no Backstage | **F5** 🟠 |
| **NV `A45`/`A46`** | Idoso ou baixo letramento; pessoa surda ou com deficiência de fala | E2–E4 (voz e DTMF) | 0800 726 2492 (texto/TTY ?), Libras por vídeo (`A62/08`, cobertura ?), familiar (`A60`) | **F7** 🟠 |
| **NV `A03`** Pescador (Seguro-Defeso) | Regime dividido entre INSS e MTE desde 01/11/2025 ✓ | E1, E5, E7, E8 | Pagamento na 2ª terça-feira ✓; biometria, CadÚnico, Reap | **FB1** 🔴 |
| **NV doméstico** | Janela de 90 dias; recolhimento omitido pelo empregador ✓ | E1, E8 | Prazo menor no W3 | **FB2** 🟠 |

---

## 3. Diagrama das raias (Mermaid)

O diagrama mostra os elementos principais de cada camada, as três linhas divisórias, o laço de *failure demand*, as lacunas e os marcadores. O detalhe completo está na matriz da Seção 2. O mesmo diagrama, acompanhado da tabela de passagens entre atores, está em `D_diagrama_asis.md`.

```mermaid
flowchart TB
  classDef conf stroke:#222,stroke-width:2px,fill:#fff,color:#111
  classDef inf stroke:#222,stroke-width:2px,stroke-dasharray:2 3,fill:#fff,color:#111
  classDef nv stroke:#222,stroke-width:2px,stroke-dasharray:8 5,fill:#f4f4f4,color:#111
  classDef linha fill:#e8e8e8,stroke:#888,color:#333,font-weight:bold
  classDef critica fill:#d7263d,stroke:#7a0010,color:#fff
  classDef alta fill:#f08a24,stroke:#8a4a00,color:#111
  classDef mediaalta fill:#f6d32d,stroke:#8a7400,color:#111
  classDef media fill:#d9d9d9,stroke:#555,color:#111
  classDef espera fill:#dbeafe,stroke:#1d4ed8,color:#111
  classDef engano fill:#ede9fe,stroke:#6d28d9,color:#111

  subgraph EF["EVIDÊNCIAS FÍSICAS"]
    direction LR
    ef1["E1 · Push/tela CTPS A12: 'parcela emitida' ✓"]:::conf
    ef2["E2 · Saudação 'CAIXA Cidadão' ✓"]:::conf
    ef3["E3 · Menu narrado (opções além da 2: ?)"]:::nv
    ef4["E4 · Pedido de CPF/PIS ✓"]:::conf
    ef5["E5 · Locução de status ✓"]:::conf
    ef6["E6 · Música e avisos ~"]:::inf
    ef7["E7 · Voz do N1 ✓"]:::conf
    ef8["E8 · Extrato, comprovante, resposta Reclame Aqui ✓"]:::conf
    prova["E2–E7 · Prova levada: ∅ (protocolo ?)"]:::nv
    ef1 --- ef2 --- ef3 --- ef4 --- ef5 --- ef6 --- ef7 --- ef8
  end

  subgraph AC["AÇÕES DO CIDADÃO (A01)"]
    direction LR
    ac1["E1 · Vê 'emitida' sem crédito; decide ligar ~"]:::inf
    ac2["E2 · Disca 0800 726 0207 ✓"]:::conf
    ac3["E3 · Navega pelo menu (DTMF) ~"]:::inf
    ac4["E4 · Digita CPF/PIS ✓"]:::conf
    ac5["E5 · Ouve o status; pede humano ~"]:::inf
    ac6["E6 · Aguarda; queda ou desistência ~"]:::inf
    ac7["E7 · Repete dados e relato ~"]:::inf
    ac8["E8 · Espera lote, vai à agência, aciona MTE ou reclama ~"]:::inf
    ac1 --> ac2 --> ac3 --> ac4 --> ac5 --> ac6 --> ac7 --> ac8
  end

  LI["═══ LINHA DE INTERAÇÃO ═══"]:::linha

  subgraph FS["FRONTSTAGE"]
    direction LR
    fs1["E1 · CAIXA Tem / WhatsApp ✓ + ⤴ CTPS Digital A12 (MTE)"]:::conf
    fs2["E2 · URA A06 ✓"]:::conf
    fs3["E3 · Menu multiprogramas A06 ✓"]:::conf
    fs4["E4 · Captura DTMF/voz A06 ~"]:::inf
    fs5["E5 · Locução automatizada A06 ✓"]:::conf
    fs6["E6 · Espera em linha ~ · humano seg–sex 8h–21h, sáb 10h–16h ✓"]:::inf
    fs7["E7 · Atendente N1 A07 (A20) ✓"]:::conf
    fs8["E8 · Agência A15, SAC A09 ✓ + ⤴ 158 A10, Facilita, SINE"]:::conf
  end

  LV["═══ LINHA DE VISIBILIDADE ═══"]:::linha

  subgraph BS["BACKSTAGE (A32 CAIXA + A20/A84)"]
    direction LR
    bs1["E1 · Recebe lote; cascata de pagamento ✓"]:::conf
    bs2["E2 · Roteamento multisites ~"]:::inf
    bs3["E3 · Roteamento A50 por programa ~"]:::inf
    bs4["E4 · NIS + batimento Receita ✓"]:::conf
    bs5["E5 · Leitura somente-consulta do último lote ✓"]:::conf
    bs6["E6 · DAC A50: distribuição por skill (A20) ~"]:::inf
    bs7["E7 · A07 consulta, sem escrita no MTE ✓"]:::conf
    bs7b["E7 · Scripts e monitoria A20 ~"]:::inf
    bs8["E8 · Retorno CAIXA→MTE; estorno ✓"]:::conf
    bs8b["E8 · Desbloqueio cadastral na agência A15 ✓ (DV2)"]:::conf
    L1["⬚ L1 · N2 interno da CAIXA? ?"]:::nv
    L2["⬚ L2 · Reenvio após devolução A28? ?"]:::nv
    bs7 -.-> L1
    bs5 -.-> L2
    bs8 -.-> L2
  end

  LII["═══ LINHA DE INTERAÇÃO INTERNA ═══"]:::linha

  subgraph PS["PROCESSOS DE SUPORTE (externos + contratos)"]
    direction LR
    ps1["E1 · eSocial (A33) → Dataprev (A21) → lote semanal MTE (A29) ✓"]:::conf
    psb["E1/E5 · Banco A28 aceita/rejeita ~"]:::inf
    ps2["E2 · Contrato 11/2021 (URA R$ 0,68) ✓"]:::conf
    ps3["E3 · Manutenção da URA (A84) ~"]:::inf
    ps4["E4 · Base CPF Receita; LGPD ✓"]:::conf
    ps5["E5 · Troca de arquivos em lote ✓"]:::conf
    ps6["E6 · Contratos multisites A20 ✓"]:::conf
    ps7["E7 · SIRCA CAIXA–MTE (A29) ✓; contratos A20 ✓"]:::conf
    ps8["E8 · Recurso/acerto MTE (A29) → novo lote ✓"]:::conf
  end

  EF ~~~ AC ~~~ LI ~~~ FS ~~~ LV ~~~ BS ~~~ LII ~~~ PS

  %% interações entre camadas
  ac2 --> fs2
  ac5 --> fs5
  ac7 --> fs7
  ac8 --> fs8
  fs5 --> bs5
  fs6 --> bs6
  fs7 --> bs7
  fs8 --> bs8b
  bs1 --> psb
  psb -- "devolução do crédito" --> L2
  bs4 --> ps4
  bs5 --> ps5
  bs7 --> ps7
  ps1 --> bs1
  ps8 --> bs1

  %% laço de failure demand
  ac8 == "failure demand: liga de novo (W3 ⏳ vs. 120 dias)" ==> ac2

  %% marcadores
  F1["F1 🔴 jogo de empurra"]:::critica
  F3["F3 🔴 perda do prazo de 120 dias"]:::critica
  F2["F2 🔴 DV1 eSocial/CNIS"]:::critica
  F4["F4 🟠 'emitida' × sem crédito"]:::alta
  F5["F5 🟠 DV2 bloqueio/selfie"]:::alta
  F6["F6 🟠 0800 × 158 (158 descartado: cobrado de celular)"]:::alta
  F7["F7 🟠 NV A45/A46"]:::alta
  F8["F8 🟡 queda sem retorno"]:::mediaalta
  F10["F10 🟡 menu congestionado"]:::mediaalta
  F9["F9 ⚪ repetição de dados"]:::media
  F11["F11 ⚪ horário × decreto"]:::media
  F12["F12 ⚪ loop de reclamação"]:::media
  W1["W1 ⏳ fila: ≤20 s/5 min; 18 h/semana sem humano"]:::espera
  W2["W2 ⏳ próxima terça de lote"]:::espera
  V1["◐ V1 'consultando' = último lote"]:::engano
  V2["◐ V2 'emitida' esconde a cadeia bancária"]:::engano
  V3["◐ V3 voz CAIXA sem acesso de escrita"]:::engano

  F4 -.- ac1
  F4 -.- ac5
  F2 -.- ef1
  F5 -.- bs4
  F5 -.- bs8b
  F6 -.- ac2
  F7 -.- ac3
  F10 -.- fs3
  F8 -.- ac6
  F11 -.- fs6
  W1 -.- ac6
  F1 -.- ac7
  F9 -.- ac7
  F1 -.- ac8
  F3 -.- ac8
  F12 -.- ac8
  W2 -.- ac8
  V1 -.- fs5
  V2 -.- fs1
  V3 -.- fs7
  V3 -.- bs7
```

---

## 4. Leitura conceitual por etapa

### E1 — Gatilho em casa (pré-serviço)
A falha nasce **fora da CAIXA e antes da ligação**. A CTPS Digital (`A12`), ponto de contato do MTE (⤴), mostra a parcela como "emitida". Enquanto isso, nos Processos de Suporte, o lote semanal ainda não foi liquidado ou o banco terceiro (`A28`) rejeitou o crédito. O status visível é verdadeiro para o MTE e enganoso para o cidadão (**◐ V2**). A tela "emitida" é a única prova que o cidadão leva para a ligação, e foi emitida por outra instituição. O cidadão leva para o 0800 um problema cuja causa está do outro lado da Linha de Interação Interna (**F4** 🟠). A cadeia de Suporte é `A33` → `A21` → `A29` → CAIXA, sem ligação direta entre a Dataprev e a CAIXA. O gatilho temporal confirmado são os 30 dias sem crédito. Os desvios **DV1** (notificação por divergência no eSocial, **F2** 🔴) e **DV2** (CAIXA Tem travado por falha na selfie, **F5** 🟠) começam aqui.

### E2 — Discagem e saudação
O cidadão escolhe o 0800 da CAIXA mesmo quando o assunto é do MTE, porque o 158 (`A10`) é cobrado quando se liga de celular (**F6** 🟠). O 158 não aparece no Frontstage desta etapa, porque o cidadão o descarta e não liga para ele. O Frontstage é só a voz gravada da URA (`A06`). Esta é a primeira etapa em que a linha "Prova que o cidadão leva" fica **vazia** (∅). No Suporte, o contrato histórico remunerava a chamada na URA sem um item separado para atendimento humano. O v3 trata isso como hipótese de incentivo à contenção (~), que reaparece em F10. **NV `A46`:** o canal de voz exclui a pessoa surda (**F7**).

### E3 — Menu da URA
A árvore de opções é **compartilhada entre vários programas**, e o cidadão precisa traduzir "minha parcela não caiu" para a classificação da CAIXA (**F10** 🟡). Só a opção 2 está confirmada. O restante da árvore é ?, o que justifica a borda tracejada no Mermaid. O roteamento por programa (`A50`) fica no Backstage, e a manutenção da árvore pelo `A84` fica em Suporte (D7).

### E4 — Identificação
É o único ponto do cenário principal em que o Backstage da CAIXA consulta um sistema externo em tempo real: o **batimento com a Receita Federal**. Quando há divergência, o resultado é o bloqueio preventivo, e a URA não oferece como desbloquear (**DV2**, **F5** 🟠). A exigência de dados antes de chegar ao humano pode conflitar com o art. 8º, parágrafo único, do Dec. 13.135/2026 (texto ✓; aplicação ao 0207 ~).

### E5 — Consulta automatizada
É o centro do diagnóstico. A locução sugere uma consulta ao vivo (**◐ V1**), mas o Backstage só **lê o último lote**. A ausência de seta entre a Dataprev (`A21`) e a CAIXA mostra por que a URA não sabe a causa do problema. A URA confirma o "emitido" sem conseguir explicar por que o crédito não chegou (**F4** 🟠). Se houve devolução pelo `A28`, o blueprint não sabe dizer se o sistema vai reenviar sozinho ou se o cidadão precisa agir (**⬚ L2**). Essa decisão cabe à CAIXA, não ao banco terceiro. Também não há protocolo verificado (**⬚ L3**). O cidadão sai da etapa sem resposta e sem prova, e pede um atendente humano.

### E6 — Fila para humano
Aqui fica o primeiro ponto de espera, **W1** ⏳. O cidadão percebe só a espera em linha. O DAC (`A50`), que distribui a chamada entre as posições do `A20`, fica no Backstage. O decreto exige até 20 s para 80% das chamadas e até 5 min para as demais. O tempo real é desconhecido (?). Pelo expediente confirmado, ficam **18 h por semana sem atendimento humano** em relação ao mínimo do decreto (**F11** ⚪). A queda da ligação sem retorno joga o cidadão de volta à E2 (**F8** 🟡). A fila disputa capacidade com o Abono e outros programas (**F10** 🟡). Os contratos multisites do `A20`, em Suporte, moldam essa operação.

### E7 — Atendimento N1
O `A07` aparece nas duas camadas. No Frontstage está a voz que fala em nome da CAIXA. No Backstage, o mesmo funcionário terceirizado consulta o sistema sem acesso de escrita e sem competência sobre o mérito (**◐ V3**). O cidadão repete o que já tinha digitado na URA (**F9** ⚪), uma quebra de contexto **dentro** do próprio Backstage. Os scripts e a monitoria do `A20` também são operação de Backstage, e só os contratos ficam em Suporte. O atendente só pode consultar e redirecionar verbalmente para um ponto ⤴ do MTE, sem transferência assistida nem protocolo comum (**F1** 🔴). Abaixo dele há uma lacuna: não se sabe se existe N2 (**⬚ L1**). A única saída institucional verificada é o SIRCA, que fica em Suporte com o MTE (`A29`).

### E8 — Desfecho ou recontato (pós-serviço)
Há quatro saídas: receber o crédito, ir à agência (`A15`), acionar o MTE pelo 158 (`A10` ⤴) ou pelo Facilita, ou **ligar de novo**. A agência **resolve** o desbloqueio cadastral do DV2 no Backstage. A URA não resolveu isso na E4, mas a solução exige que o cidadão vá até lá: ela existe, só que fora do canal por onde ele entrou. As saídas pelo MTE passam por **W2** ⏳, porque toda correção depende do próximo lote. A última saída fecha o laço E8 → E2 (*failure demand*) e soma **W3** ⏳ contra o prazo de 120 dias (**F3** 🔴). Os canais de reclamação devolvem o cidadão ao próprio 0800 (**F12** ⚪), e esse vaivém deixa espaço para golpistas (`A44`). Só nesta etapa aparece uma prova que o cidadão pode guardar, e ela vem quase sempre de canais de escalada, não da URA.

### Síntese
O blueprint mostra quatro padrões estruturais:
1. **A causa fica abaixo da Linha de Interação Interna** (MTE, Dataprev, `A28`) e **a demanda chega acima da Linha de Interação** (URA da CAIXA). Nenhum elemento da CAIXA atravessa a linha interna com poder de resolver.
2. **A Linha de Visibilidade engana em três pontos** (V1–V3). Por isso o cidadão sente que foi "atendido", mas o problema não foi resolvido.
3. **Não há prova nas etapas E2–E7**, então cada recontato começa do zero.
4. **O laço E8 → E2 tem prazo para acabar**: os 120 dias transformam a espera (W) em perda definitiva (F3).

---

## 5. Apêndice de rastreabilidade

### 5.1 Regra geral (células da matriz)

A célula **Camada × E*k*** da matriz corresponde ao item da **Seção 3, Etapa *k*** do v3, conforme a tabela abaixo. Os marcadores ✓ ~ ? reproduzem o rótulo que a afirmação tem no v3.

| Camada | Item do v3 |
|---|---|
| Evidências Físicas e Prova que o cidadão leva | (b) |
| Ações do Cidadão | (a) |
| Frontstage | (c) |
| Backstage | (d), só a parte interna da CAIXA (D1) |
| Processos de Suporte | (d), a parte externa à CAIXA, e (e) |
| Fail points | (g) e Seção 5 |

**Exceções pelas decisões D1 e D13–D23:**
- Os elementos do MTE, da Dataprev, da Receita Federal e do `A28` que o v3 coloca no Backstage (Seção 2, linha "Backstage", E1, E5 e E8) foram **movidos para Processos de Suporte**.
- Os elementos ⤴ (`A12`, `A10`, Facilita, `A11/63`, `A56/57`) continuam no Frontstage, marcados como externos.
- A fila DAC (`A50`), que o v3 coloca no Frontstage da E6, foi **movida para o Backstage** (D17).
- Os scripts e a monitoria do `A20`, que o v3 coloca em Suporte na E7, foram **movidos para o Backstage**. Em Suporte ficam só os contratos (D16).
- O desbloqueio cadastral na agência, que vem de E8(a)(2) no v3, foi registrado no **Backstage da E8** (D22).

### 5.2 Marcadores

| Elemento | Origem no v3 | Referências do v3 |
|---|---|---|
| F1 🔴 | Seção 5, ordem 1; E7(g)(1) | Ref. 6, 25, 34, 39 |
| F2 🔴 | Seção 5, ordem 2; E1(g)(1), E5(g)(2) | Ref. 15, 25, 39 |
| F3 🔴 | Seção 5, ordem 3; E8(g)(2) | Ref. 30 |
| F4 🟠 | Seção 5, ordem 4; E1(g)(2–3), E5(g)(1) | Ref. 34 |
| F5 🟠 | Seção 5, ordem 5; E1(g)(4), E4(g)(1) | Ref. 1, 34 |
| F6 🟠 | Seção 5, ordem 6; E2(g)(1) | Ref. 20 |
| F7 🟠 | Seção 5, ordem 7; E2(g)(2), E3(g)(3) | Ref. 4, 10, 11, 22, 39 |
| F8 🟡 | Seção 5, ordem 8; E6(g)(1), E7(g)(3) | Ref. 7 |
| F9 ⚪ | Seção 5, ordem 9; E7(g)(2) | Ref. 7 |
| F10 🟡 | Seção 5, ordem 10; E3(g)(1), E6(g)(3–4) | Ref. 2, 27, 39 |
| F11 ⚪ | Seção 5, ordem 11; E6(g)(2) | Ref. 4, 7, 8 |
| F12 ⚪ | Seção 5, ordem 12; E8(g)(1, 3) | Ref. 34, 36 |
| FB1 🔴 | Seção 5, B1; Ritos diferenciados | Ref. 14, 16, 26, 28, 32 |
| FB2 🟠 | Seção 5, B2; Ritos diferenciados | Ref. 13, 25 |
| W1 ⏳ | E6(c), E6(f); Seção 6, item 7 | Ref. 4, 7 |
| W2 ⏳ | E1(g)(3), E8(d); Seção 6, item 5; Ritos diferenciados | Ref. 1, 21 |
| W3 ⏳ | E1(f), E8(g)(2); Ritos diferenciados | Ref. 6, 13, 30 |
| ◐ V1 | Seção 4, Linha de Visibilidade, caso (1) | — (inferência analítica do v3) |
| ◐ V2 | Seção 4, Linha de Visibilidade, caso (2) | Ref. 34 |
| ◐ V3 | Seção 4, Linha de Visibilidade, caso (3) | Ref. 5, 39 |
| ⬚ L1 | E7(d); Seção 4 (Linha de Interação Interna, i); Seção 6, item 3 | `AUD14` |
| ⬚ L2 | E1(d), E5(d); Seção 4 (Visibilidade, caso 2); Seção 6, item 4 | `AUD13` |
| ⬚ L3 | E5(b), E7(b); Seção 6, item 2 | Ref. 8, 38 |
| DV1 | E1(a) gatilho (3), E1(d) | Ref. 15, 39 |
| DV2 | E1(a) gatilho (4), E4(d), E8(a)(2) | Ref. 1, 34 |
| 18 h/semana (W1) | Cálculo deste documento a partir de E6(c) ✓ e E6(f) ✓ | Ref. 4, 7 |

### 5.3 O que este documento acrescenta ao v3

1. **Reclassificação das camadas pela decisão D1.** Os elementos externos à CAIXA saíram do Backstage e foram para Processos de Suporte, e o marcador ⤴ passou a indicar os pontos de contato do MTE.
2. **Posição de cada ator nas camadas** (Seção 1.4, D13–D23). Inclui atores em duas camadas (`A07`, `A20`, `A12`, `A15`) e a lacuna L2 separada do `A28`, que a origina.
3. **Pontos de espera W1–W3**, incluindo o cálculo das 18 h semanais sem humano.
4. **Linha "Prova que o cidadão leva"**, com o vazio (∅) registrado como achado em E2–E7.
5. **Marcador ◐**, que separa a visibilidade enganosa dos fail points.
6. **Correção da atribuição metodológica** (Seção 1.1).
