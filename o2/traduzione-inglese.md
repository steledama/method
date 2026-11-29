---
summary: "Inglese lingua canonica, italiano secondario (custode, 2026-11-07). Forma fissata in kb/translation.md con il controllo o3/translations.py nel gate. Dal 2026-11-29 anticipata per sdr: lotti di README e nodi subito, accanto allo snellimento; le skill nascono in inglese col canone; il nome non la blocca."
cycle: dev
---

# Traduzione in inglese

## Origine

La proposta l'ha portata la sessione `nixos` su `deck`, inoltrata il
2026-11-07 su richiesta del custode, insieme alla licenza: prima la licenza
(commit `d00059d`, che copre anche le traduzioni), poi la traduzione. Il
messaggio non porta autorizzazioni nuove.

## Decisioni

Il 2026-11-07 il custode ha deciso:

- la lingua principale è l'inglese, quella secondaria l'italiano: fa fede
  l'inglese;
- accettate le proposte su perimetro, allineamento, adottanti e ordine;
- collocazione nel file gemello (`kb/node.it.md`), non in un albero
  separato;
- si fissa la forma, le traduzioni non ancora.

La forma vive in [language](../kb/language.md); il controllo
deterministico è `o3/translations.py check`, lanciato dal gate di `/commit`.

## Urgenza dal 2026-11-29

`sdr`, repo pubblico in inglese, adotta il metodo
([diffusione-oltre-custode-unico](diffusione-oltre-custode-unico.md),
«Adozione di `sdr`»). Il custode lo indica come ottimo motivo per anticipare
la traduzione e renderla più urgente: un adottante pubblico in inglese legge
oggi un canone in italiano.

Il custode decide il nuovo ordine lo stesso giorno, su proposta dell'agente:

- **README, hub e nodi `kb/` subito**, in parallelo con lo
  [snellimento-skill](snellimento-skill.md), che non tocca i nodi: è ciò
  che `sdr` legge attraverso il symlink;
- **le skill non si traducono a parte**: nascono in inglese quando
  diventano canone ([skill-dal-canone](skill-dal-canone.md)), così non si
  traducono due volte e gli adottanti recepiscono forma e lingua insieme;
- **prima del nome**: la dipendenza dal [nome-del-progetto](nome-del-progetto.md)
  nasceva da «una rinomina sola prima del pacchetto», ma è il pacchetto ad
  aver bisogno di entrambi. Rinominare dopo è una sostituzione quasi
  meccanica, e il nome si sceglie meglio sul canone già in inglese;
- **i nomi dei file passano all'inglese**, deciso dal custode lo stesso
  giorno, e si cambiano con il primo lotto e una prescrizione, senza
  aspettare il nome.

## Primo lotto, 2026-11-29

- `README.md` e l'hub `kb/cognitive-artifact-design.md` in inglese, coi
  gemelli `README.it.md` e `kb/cognitive-artifact-design.it.md`;
- il glossario in `kb/translation.md`, proposto dall'agente e da ratificare
  dal custode;
- gli strumenti con nomi inglesi, il marker `i3/method-alignment.md` e il
  profilo `o3/deadlines.toml`, con gli shim ai vecchi nomi e la prescrizione
  `o3/english-tool-names.md`;
- restano in italiano le chiavi strutturali del canone (`stato`,
  `Connessioni`): si passa a `status` e `Connections` quando i nodi sono
  tutti tradotti, con un profilo di `method` o un default nuovo, non a metà.

Secondo lotto, stesso giorno: il gruppo «Artefatto, conoscenza e
manutenzione» del catalogo (`node`, `knowledge-base`, `kb-content-typology`,
`project-structure`, `adoption`, `kb-tools`, `method-observatory`,
`cognitive-fidelity`, `translation`, `design-principles`), coi gemelli. I
link dei gemelli puntano agli altri gemelli quando esistono.

Terzo lotto, stesso giorno: «Fondamenti teorici», dodici nodi coi gemelli.

Quarto lotto, stesso giorno: i poli di «Poli, archi e rappresentazioni»
(`goal`, `goal-register`, `development-goal`, `world`, `world-register`,
`development-meta-cycle`, `action-cycle-matrix`).

Quinto lotto, stesso giorno: il resto di «Poli, archi e rappresentazioni»
(archi, stadi, viste, presentazione, connessione, pace layering).

Sesto lotto, stesso giorno: «Sviluppo e governo» (`method-development`,
`session-messaging`, `consent`).

Settimo lotto, stesso giorno: «Componenti della ricetta» (`claude`,
`readme`, `plan`, `tasks`, `verdict`, `git-history`, `skill`,
`skill-composition`, `source-of-truth`). Con questo tutti i nodi `kb/` hanno
sorgente inglese e gemello italiano.

Ottavo lotto, stesso giorno: il catalogo `kb/kb.md` col gemello
`kb/kb.it.md`, che linka i gemelli dei nodi, e il testo del deck
`presentation/presentation.md` col gemello `presentation.it.md`. Le sette
tavole PNG del deck sono disegni con testo italiano incorporato: vanno
ridisegnate in inglese, con l'italiano come variante, ed è lavoro a parte.

Restano: le tavole del deck, poi le chiavi
strutturali del canone (`stato` → `status`, `Connessioni` → `Connections`,
le sezioni del plan) e le parti in sola lingua: collezioni, register,
`CLAUDE.md`, `AGENTS.md`, `autonomy.md`.

## Taglio netto, 2026-11-29

Il custode decide che il canone è solo inglese: niente gemelli, niente
ripieghi italiani nel codice, nei nodi, nelle collezioni, nelle skill. Gli
adottanti si adeguano subito, con una prescrizione unica. La regola e la
tabella delle chiavi stanno in `kb/language.md` (era `translation.md`).

Fasi:

1. via i gemelli `.it.md` e `translations.py` (fatto);
2. chiavi strutturali in inglese senza ripiego, via shim e vecchi nomi;
3. codice in inglese: identificatori, messaggi, commenti, moduli;
4. collezioni e register in inglese, nomi dei file compresi, con `CLAUDE.md`,
   `AGENTS.md`, `autonomy.md`;
5. skill in inglese;
6. prescrizione unica per gli adottanti e avviso alle sessioni.

## Da fare, su indicazione del custode

La pausa legata all'osservazione del ciclo senza custode è finita il
2026-11-23, col suo ritiro.

- **Lotti.** Ogni lotto riscrive in inglese il sorgente e ne deriva il
  gemello italiano con `fonte:`. Si comincia da `README.md` e dall'hub
  `cognitive-artifact-design.md`, poi i nodi `kb/` e il deck.
- **Solo inglese.** Le skill si scrivono in inglese dentro
  [skill-dal-canone](skill-dal-canone.md), non in un lotto proprio. Le collezioni `i1/`–`i3/` e `o1/`–`o3/`, i register,
  `CLAUDE.md`, `AGENTS.md` e `autonomy.md` passano all'inglese senza
  gemello.
- **Strumenti.** Le etichette che gli strumenti cercano nei testi (per
  esempio `Connessioni:` in `o3/kb_tools.py`, le sezioni delle viste) vanno
  rese bilingui o tradotte insieme al lotto che le tocca, perché l'audit non
  si rompa. Dal 2026-11-29 è un blocco reale: `sdr`, in inglese, non passa
  l'audit perché `o3/kb_tools.py` riconosce solo `stato:`, i suoi valori e
  `Connessioni:`, e il profilo non li rinomina
  ([diffusione-oltre-custode-unico](diffusione-oltre-custode-unico.md),
  «Adozione di `sdr`», attrito 1). Dal 2026-11-29 il profilo le dichiara
  (`[maturity]` e `connections` in `o3/kb_tools.toml`, `kb/node.md`): col
  primo lotto resta da scegliere il default inglese del canone. Restano in
  italiano `o3/kb_profile.py`, che legge solo `kb/` e `stato`, e le
  etichette delle viste. Il glossario deve fissare anche «custode» (`sdr` usa
  «custodian»).
- **Nomi dei file.** Oggi convivono indici in inglese (`prescriptions.md`,
  `verdicts.md`) e strumenti in italiano (`prescriptions.py`, `deadlines.py`,
  `lanciatore.py`), e item delle collezioni in italiano. Il 2026-11-29 il
  custode decide che passano tutti all'inglese, script e item. Gli script
  sono path che host e adottanti lanciano, quindi la rinomina va col primo
  lotto e una prescrizione in `o3/` (rilievo della revisione del
  2026-11-13).
- **Adottanti.** Il cambio di lingua del canone si recepisce con il normale
  `/method` di ciascun adottante: la delega di questo repo non li copre.
  Quando i primi nodi passano all'inglese, una prescrizione in `o3/` lo
  segnala.
