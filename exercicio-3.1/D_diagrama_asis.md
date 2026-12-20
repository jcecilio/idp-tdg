# Diagrama da jornada AS-IS: Atendimento ao Seguro-Desemprego pela URA da CAIXA

**Origem:** este diagrama vem do Service Blueprint da Parte C (`C_blueprint_asis.md`), e esse blueprint vem das decisões registradas no grill-me (`C_grill_transcript.md`: Q1–Q13 definem o modelo, Q14–Q24 a camada de cada ator). A evidência de cada elemento está no `B_relatorio_assistente_v3.md`.

**Cenário:** trabalhador formal (`A01`) cuja parcela aparece como "emitida" na CTPS Digital, mas não foi creditada. **Organização focal:** CAIXA (`A32`).

## 1. Fluxo principal e passagens entre atores

O diagrama abaixo mostra só a sequência de passagens (*handoffs*): quem entrega o quê a quem, em que etapa e por qual linha do blueprint. A versão com as cinco raias completas está na Seção 3 do `C_blueprint_asis.md`.

```mermaid
flowchart LR
  classDef cidadao fill:#dbeafe,stroke:#1d4ed8,color:#111
  classDef caixa fill:#fff,stroke:#222,stroke-width:2px,color:#111
  classDef externo fill:#f4f4f4,stroke:#555,stroke-dasharray:4 3,color:#111
  classDef lacuna fill:#fff,stroke:#999,stroke-dasharray:8 5,color:#555
  classDef fail fill:#d7263d,stroke:#7a0010,color:#fff

  A01(["A01 · Trabalhador formal"]):::cidadao
  A33["A33 · Empregador (eSocial)"]:::externo
  A21["A21 · Dataprev (CNIS/eSocial)"]:::externo
  A29["A29 · MTE (lote semanal, Facilita, recurso)"]:::externo
  A12["A12 · CTPS Digital (⤴ MTE)"]:::externo
  A06["A06 · URA CAIXA Cidadão 0800 726 0207"]:::caixa
  A50["A50 · Fila/DAC (A20)"]:::caixa
  A07["A07 · Atendente N1 (A20)"]:::caixa
  SIS["Sistema interno CAIXA (somente consulta)"]:::caixa
  A28["A28 · Banco terceiro"]:::externo
  A15["A15 · Agência CAIXA"]:::caixa
  A10["A10 · Alô Trabalho 158 (⤴ MTE)"]:::externo
  L1["⬚ L1 · N2 interno CAIXA?"]:::lacuna
  L2["⬚ L2 · Reenvio após devolução?"]:::lacuna

  A33 -- "E1 · envia a dispensa" --> A21
  A21 -- "E1 · habilita e calcula" --> A29
  A29 -- "E1 · mostra 'parcela emitida'" --> A12
  A12 -- "E1 · vê o status, sem crédito" --> A01
  A29 -- "E1 · lote semanal (Linha de Interação Interna)" --> SIS
  SIS -- "E1 · paga via TED/PIX" --> A28
  A28 -. "E1/E5 · devolve o crédito" .-> SIS
  SIS -.-> L2
  A01 -- "E2 · liga (Linha de Interação)" --> A06
  A06 -- "E3–E4 · menu DTMF e CPF/PIS" --> A01
  A06 -- "E5 · consulta o último lote (Linha de Visibilidade)" --> SIS
  SIS -- "E5 · status sem a causa" --> A06
  A06 -- "E6 · transbordo" --> A50
  A50 -- "E6 · distribui por skill" --> A07
  A07 -- "E7 · consulta, sem escrita" --> SIS
  A07 -.-> L1
  A07 -- "E7 · SIRCA (Linha de Interação Interna)" --> A29
  A07 -- "E7 · redireciona verbalmente" --> A01
  A01 -- "E8 · vai à agência" --> A15
  A01 -- "E8 · aciona o MTE" --> A10
  A10 -- "E8 · Facilita/recurso" --> A29
  A29 -- "E8 · acerto gera novo lote (W2)" --> SIS
  A01 == "E8 → E2 · failure demand: liga de novo (W3, prazo de 120 dias)" ==> A06

  F1["F1 🔴 jogo de empurra"]:::fail
  F4["F4 🟠 'emitida' × sem crédito"]:::fail
  F3["F3 🔴 perda do prazo de 120 dias"]:::fail
  F1 -.- A07
  F4 -.- A12
  F3 -.- A01
```

## 2. Tabela de passagens (relações explícitas)

| # | Etapa | De → Para | O que passa | Linha atravessada | Evidência (v3) | Fail point / marcador |
|---|---|---|---|---|---|---|
| 1 | E1 | Empregador `A33` → Dataprev `A21` | Dados da dispensa pelo eSocial | Suporte (externo) | ✓ | F2 (desvio DV1) |
| 2 | E1 | Dataprev `A21` → MTE `A29` | Habilitação e cálculo do benefício | Suporte (externo) | ✓ | — |
| 3 | E1 | MTE `A29` → CTPS Digital `A12` → `A01` | Status "parcela emitida" | Interação (⤴ MTE) | ✓ | ◐ V2, F4 |
| 4 | E1 | MTE `A29` → CAIXA (sistema interno) | Lote semanal de pagamento | **Interação Interna** | ✓ | W2 |
| 5 | E1/E5 | CAIXA → banco `A28` → CAIXA | Crédito por TED/PIX e possível devolução | Suporte (externo) | ✓ / devolução ? | ⬚ L2, F4 |
| 6 | E2 | `A01` → URA `A06` | Ligação para o 0800 726 0207 | **Interação** | ✓ | F6, F11 |
| 7 | E3–E4 | URA `A06` ↔ `A01` | Menu DTMF e pedido de CPF/PIS | Interação | ✓ / ~ | F10, F7 (NV), F5 (DV2) |
| 8 | E5 | URA `A06` → sistema interno | Consulta somente-leitura do último lote | **Visibilidade** | ✓ | ◐ V1 |
| 9 | E5 | Sistema interno → URA `A06` → `A01` | Status sem a causa do não crédito | Visibilidade → Interação | ~ | F4, ⬚ L3 |
| 10 | E6 | URA `A06` → fila `A50` → N1 `A07` | Transbordo para humano | Visibilidade | ~ | W1, F8 |
| 11 | E7 | N1 `A07` → sistema interno | Consulta, sem escrita no MTE | Visibilidade | ✓ | ◐ V3, F9, ⬚ L1 |
| 12 | E7 | N1 `A07` → MTE `A29` (SIRCA) | Encaminhamento institucional | **Interação Interna** | ✓ | F1 |
| 13 | E7 | N1 `A07` → `A01` | Redirecionamento verbal (agência, 158, Facilita) | Interação | ~ | F1 |
| 14 | E8 | `A01` → agência `A15` / 158 `A10` → MTE `A29` | Desbloqueio, recurso ou acerto | Interação (⤴ MTE) | ✓ | F1, F12 |
| 15 | E8 | MTE `A29` → CAIXA | Novo lote depois do acerto | **Interação Interna** | ✓ | W2 |
| 16 | E8 → E2 | `A01` → URA `A06` | Nova ligação (*failure demand*) | Interação | ~ | **W3**, **F3** |

**Legenda:** ✓ `[CONFIRMADO]` · ~ `[INFERIDO]` · ? `[NÃO VERIFICADO]` · ⤴ ponto de contato do MTE, fora da CAIXA · ⬚ lacuna de bastidor · ◐ visibilidade enganosa · W ponto de espera. A numeração dos fail points segue a Seção 5 do v3.

## 3. Leitura

A causa do problema está do lado do MTE e da Dataprev (passagens 1–4), do outro lado da Linha de Interação Interna. A demanda, porém, chega à URA da CAIXA (passagem 6). Na CAIXA, nada atravessa essa fronteira com poder de resolver: o N1 só consulta (11) e encaminha (12), e o cidadão sai redirecionado (13). Por isso a jornada não termina na E8 e volta para a E2 (16). Cada volta custa pelo menos um ciclo semanal de lote (W2) e consome o prazo de 120 dias, até o ponto em que o F3 se torna irreversível.
