---
fonte: 705cb408515833b2dd2ca497c215ea7d9325c681
---

# Cognizione condivisa

Framework metodologico e osservatorio cross-repo per il _cognitive artifact
design_: la progettazione di artefatti cognitivi che sostengono la cognizione
condivisa tra umano e modelli di intelligenza artificiale lungo l'intero ciclo
d'azione.

[Read in English](README.md).

Questo repository ha due funzioni complementari. La prima è custodire il metodo
portabile: KB riflessiva, strati input/output, membrana `world`, struttura di
progetto, strumenti, principi guida e ciclo di lavoro. La seconda è osservare
come il metodo viene applicato nei progetti adottanti, confrontando artefatti,
componenti, strumenti, skill, nodi, task e segnali di salute.

Il metodo è portabile tra progetti di natura diversa. Il nucleo è universale —
principi, anatomia dell'artefatto e ciclo operativo — mentre le
personalizzazioni sono esplicite: ogni progetto estende il metodo con Goal,
Mondo, fonti di verità, rappresentazioni e strumenti propri del dominio. Le
differenze tra progetti non sono rumore: sono materiale di analisi per capire
cosa generalizzare, cosa lasciare locale e cosa trasformare in task operativo.

Lo sviluppo alterna esigenze emerse dagli adottanti e cornici teoriche che
aiutano a interpretarle. Il canone torna ai progetti come conoscenza e
prescrizioni, mentre ciascun adottante governa la propria coda. Il criterio e i
confini di questi movimenti vivono in
[method-development](kb/method-development.it.md).

## Il dominio in breve

Il dominio è il metodo stesso. Il suo Mondo runtime comprende i progetti
adottanti e le fonti teoriche dichiarati in [world.md](world.md); il Mondo di
sviluppo è l'artefatto che custodisce il canone, con i nodi `kb/` al centro.

Progettiamo l'artefatto persistente perché sostenga il sistema cognitivo che
nasce nell'uso tra umano e LLM. Per questa distinzione e i fondamenti si
parte dall'hub [cognitive-artifact-design](kb/cognitive-artifact-design.it.md). Il
modello illustrato vive nel deck
[presentation/presentation.md](presentation/presentation.md), i
criteri progettuali in [design-principles](kb/design-principles.it.md).

Il lessico ha due registri. Nella **teoria** (cognizione distribuita, Norman)
«agente» è chiunque agisca con l'artefatto, umano o macchina, e umano e LLM
sono le due categorie del sistema cognitivo ([agent](kb/agent.it.md)). Nel
lessico **operativo**, chi fa cosa nel repository:

- **agente** è l'IA che opera nel repository; dove servono tutti e due si dice
  «i due agenti»;
- **custode** è il ruolo che decide: Goal, Mondo, criteri e autorizzazioni. Lo
  ricopre una persona, dichiarata nel register `goal.md`;
- **umano** resta la categoria, per esempio il lettore umano di una vista, chi
  che sia: non tutti i lettori sono il custode;
- **utente** è l'interlocutore della sessione con l'agente, di solito il
  custode ma non per forza; LLM e modello indicano la tecnologia sostituibile
  sotto l'agente.

## Metodo

Questo è il repository **canonico** del metodo: non lo adotta, lo custodisce. I
repo adottanti leggono il canone a una versione pubblicata; i repo di sviluppo
del custode, sull'host di sviluppo, lo leggono anche da `main` attraverso il
symlink `method/`. Qui il
territorio e le superfici sono dichiarati nel register [`world.md`](world.md) e
la superficie Drive delle fonti vive come `gdrive/` gitignorato, non come
`world/`. L'hub d'ingresso è
[`cognitive-artifact-design.md`](kb/cognitive-artifact-design.it.md), il solo nome
di nodo assunto stabile come punto d'aggancio. Questa è la **sezione README
canonica** ([readme](kb/readme.it.md)) comune ai repo adottanti: dichiara l'adozione
e punta ai due poli, che vivono nei register di root — [`goal.md`](goal.md) (il
nord: obiettivi e puntatori ai segnali) e [`world.md`](world.md) (il
territorio: gli adottanti, le superfici della membrana, le fonti) — da cui la
home ricava i poli Goal e World rendendone l'intro.

## Orientarsi

La root rende visibile la struttura del progetto
([project-structure](kb/project-structure.it.md)). Le sei collezioni portano nel
nome la sigla del loro stadio (`i1`–`i3`, `o1`–`o3`); ogni item dichiara nel frontmatter la facet
`ciclo: dev|runtime`, letta dal Mondo su cui insiste — artefatto → `dev`,
adottanti → `runtime` — dentro la relazione tra runtime cycle e development
meta-cycle ([development-meta-cycle](kb/development-meta-cycle.it.md)).

**Collezioni del ciclo**, ciascuna col proprio indice:

- **[i1/](i1/perceptions.md)** — Perceive: i segnali catturati valenza-neutri
  (indice `perceptions.md`)
- **[i2/](i2/interpretations.md)** — Interpret: le sintesi sorgente (indice
  `interpretations.md`)
- **[i3/](i3/verdicts.md)** — Compare: un file per filo aperto, aggiornato in
  place (indice `verdicts.md`)
- **[o1/](o1/plan.md)** — Plan: i task aperti, prioritizzati, con dipendenze e
  ciclo (`plan.md`)
- **[o2/](o2/tasks.md)** — Specify: i dettagli e il contesto dei task aperti
  (indice `tasks.md`)
- **[o3/](o3/prescriptions.md)** — Perform: i runbook di propagazione e gli
  **esecutori deterministici**, gli strumenti registrati nell'indice
  (`prescriptions.md`)

**Componenti trasversali**:

- **[kb/](kb/kb.md)** — il nucleo di conoscenza formalizzata della system image;
  il catalogo è l'indice interno omonimo [`kb/kb.md`](kb/kb.md)
- **[presentation/](presentation/)** — il deck, racconto curato
  dell'artefatto, con le sue tavole
- **`view/`** — le viste generate, non versionate: `index.html` (la home della
  system image), le pagine 1:1 di register e collezioni, il deck reso e gli
  asset. `python3 o3/view/build.py` le genera dal checkout come anteprima;
  `deck` le pubblica da commit pulito sulla porta 8001, alle sole reti
  private (servizio utente dichiarato nel repo `nixos`);
  `python3 o3/view/serve.py` serve l'anteprima a mano sulla 8000 da qualsiasi host

**Criteri di autonomia** — [`autonomy.md`](autonomy.md) dichiara gli atti
delegati, i confini riservati al custode e il resoconto del ciclo. Si legge
con le regole operative prima di agire; il governo operativo può essere
delegato mantenendo la custodia umana di scopi, territorio e deleghe.

**Register dei poli** — puntano _fuori_ dall'artefatto, ai due confini del
ciclo:

- **[goal.md](goal.md)** — il polo superiore: il nord declinato in obiettivi,
  ognuno coi puntatori ai segnali che lo misurano; custode
  umano ([goal](kb/goal.it.md))
- **[world.md](world.md)** — il polo inferiore: il territorio (gli adottanti),
  le superfici della membrana e la provenienza delle fonti-mondo autorevoli,
  base dei `## Riferimenti` (i3) ([world](kb/world.it.md))

Il cruscotto di lavoro è la coppia [`o1/plan.md`](o1/plan.md) (lato esecuzione:
i task aperti) e [`i3/`](i3/verdicts.md) (lato valutazione: i verdetti aperti).
L'ordine di bootstrap è `README → CLAUDE → nodo`.

## Funzioni del repo

- **Metodo portabile** — il modello e la ricetta vivono nei nodi indicizzati da
  [`kb/kb.md`](kb/kb.md).
- **Osservatorio cross-repo** — il protocollo vive in
  [`method-observatory`](kb/method-observatory.it.md): `method` riceve i
  contributi per issue e PR ([canale-in-entrata](o2/canale-in-entrata.md)) e
  i riscontri dei coordinatori dei gruppi, invece di leggere ogni adottante.
- **Strumenti comuni** — esecutori e runbook sono registrati in
  [`o3/prescriptions.md`](o3/prescriptions.md); capacità e limiti in
  [`kb-tools`](kb/kb-tools.it.md) e [`skill`](kb/skill.it.md).
- **Viste e presentazione** — le viste generate vivono in `view/`, fuori da git,
  con la disciplina della derivazione in [`view`](kb/view.it.md) e build,
  servizio e pubblicazione in [`view-publishing`](kb/view-publishing.it.md); il deck curato
  in [`presentation/`](presentation/), con la sua disciplina in
  [`presentation`](kb/presentation.it.md).

## Come collegare un nuovo progetto

I progetti adottanti sono il Mondo runtime, indicizzati nel register
[`world.md`](world.md). Il protocollo d'ingresso vive in
[`method-observatory`](kb/method-observatory.it.md); la lettura di un repo esistente
attraverso i sei stadi in [`adoption`](kb/adoption.it.md); la forma della sezione Metodo,
dei due register e delle connessioni intenzionali vive in
[`readme`](kb/readme.it.md), [`goal-register`](kb/goal-register.it.md),
[`world-register`](kb/world-register.it.md) e
[`method-development`](kb/method-development.it.md).

## Lingua

La lingua canonica di `method` è l'inglese, l'italiano è secondario: README,
nodi `kb/` e deck hanno una copia gemella `nome.it.md` derivata
dall'inglese, il resto vive in sola lingua inglese. La forma è in
[`translation`](kb/translation.it.md). La traduzione procede a lotti dal task
[`o2/traduzione-inglese.md`](o2/traduzione-inglese.md): il primo lotto copre
questo README e l'hub; gli altri nodi, il deck e le collezioni di lavoro sono
ancora in italiano.

## Licenza

Copyright © 2026 Stefano Pompa. Il repository usa due licenze copyleft: chi
ridistribuisce il metodo modificato lo restituisce con la stessa licenza.

- **Codice** — `o3/`, `tests/`, le skill in `.claude/skills/` e
  `.codex/skills/` (compresi i `SKILL.md`), la configurazione degli strumenti
  (`pyproject.toml`, `.pi/`): [GPL-3.0-or-later](LICENSE).
- **Testi** — tutto il resto: i nodi in `kb/`, le collezioni `i1/`–`i3/` e
  `o1/`–`o2/`, i register, `README.md`, `CLAUDE.md`, `AGENTS.md`,
  `autonomy.md` e il deck in `presentation/` con le immagini:
  [CC BY-SA 4.0](LICENSE-docs).

Le licenze valgono anche per le traduzioni. Le opere di terzi citate o
riassunte restano dei rispettivi autori.
