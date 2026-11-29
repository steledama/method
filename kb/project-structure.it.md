---
fonte: 101ca299c5ca6a04aa76bf419a65fcc028ef8501
---

# Project structure

La struttura rende visibili le funzioni dell'artefatto e colloca ogni file nel
luogo in cui viene usato. I nomi standard permettono a umano e agente di
orientarsi allo stesso modo nei diversi progetti; il contenuto resta specifico
del dominio.

## Componenti

- `README.md` — orientamento al dominio e accesso al cruscotto;
- `CLAUDE.md` — regole operative per agenti;
- `AGENTS.md` — wrapper agent-agnostico con ordine di lettura;
- `goal.md` — direzione, obiettivi e segnali (`goal-register`);
- `world.md` — territorio, superfici esterne e fonti (`world-register`);
- `autonomy.md` — criteri e confini della delega concessa dal custode (`consent`);
- `kb/` — conoscenza stabile, catalogata in `kb/kb.md`;
- `presentation/` — sorgente del deck, il racconto curato dell'artefatto, e le sue tavole;
- `view/` — home, pagine generate dalle fonti e asset, chiusa su se stessa; non
  si versiona e l'host privilegiato la pubblica da commit pulito;
- `i1/`, `i2/`, `i3/` — percezioni, interpretazioni e verdetti;
- `o1/`, `o2/`, `o3/` — piano, specifiche operative e prescrizioni/esecutori.

Le sei collezioni del ciclo hanno un indice interno:

- `i1/perceptions.md`;
- `i2/interpretations.md`;
- `i3/verdicts.md`;
- `o1/plan.md`;
- `o2/tasks.md`;
- `o3/prescriptions.md`.

`goal.md` e `world.md` sono register, non collezioni: sintetizzano i due confini
del ciclo e forniscono alla home le rispettive intro. `autonomy.md` è il
register dell'autorità: si legge prima di agire e non aggiunge uno stadio. Gli adottanti leggono
i nodi canonici a una versione pubblicata di `method`; nei repo di sviluppo
del custode `method/` li espone tramite symlink su `main`
(`method-development`, «Versioni»). Le superfici esterne concrete
(`gdrive/`, mount, sync, servizi) sono dichiarate in `world.md`, gitignorate
quando locali e chiamate per ciò che sono. Il grezzo di percezione senza
significato fuori dal ciclo resta invece in `i1/`, gitignorato (cfr. `perceive`).

I file che un harness legge da un path suo (`.claude/`, `.codex/`) sono binding,
non sede: il contenuto vive nello stadio che gli spetta e il file dell'harness
vi punta o scompare. Le skill hanno la sorgente in `.claude/skills/` e i wrapper
in `.codex/skills/`; le regole della sessione vivono nei register e nelle skill.

## Criterio di collocazione

La collocazione segue funzione e denotazione del contenuto. La frequenza di
cambiamento aiuta a riconoscere responsabilità da disaccoppiare, ma non decide
da sola la destinazione (`pace-layering`):

- conoscenza durevole → `kb/`;
- segnale catturato → `i1/`;
- sintesi → `i2/`;
- verdetto aperto → `i3/`;
- supervisione del lavoro → `o1/plan.md`;
- dettaglio di un task aperto → `o2/`;
- prescrizione, runbook o esecutore → `o3/`;
- istruzione per l'agente → `CLAUDE.md` o una skill;
- orientamento del lettore → `README.md`;
- racconto curato dell'artefatto → `presentation/`;
- rappresentazione derivata → `view/`, generata da `o3/view/`;
- asset con significato autonomo nel dominio runtime → superficie dichiarata in
  `world.md`; nel ciclo di sviluppo il Mondo è invece l'artefatto stesso.

Il corpo applicativo o dichiarativo di un progetto può vivere in `o3/` quando è
ciò con cui l'artefatto agisce sul proprio Mondo. Le sottocartelle restano una
scelta del dominio.

I file che una toolchain richiede in root (`flake.nix`, `package.json`, lock e
dotfile) sono eccezioni tecniche. Cache, log e intermedi rigenerabili non si
versionano. Ogni altra eccezione deve avere una funzione distinta; se duplica
README, CLAUDE, un register, un indice o un nodo, va rimossa o ricollocata.

## Convenzioni

- file riconosciuti per nome da strumenti o agenti: `README.md`, `CLAUDE.md`,
  `AGENTS.md`;
- nomi strutturali e register in lowercase;
- nodi `kb/` in inglese, lowercase, singolare e con trattini;
- nodi `kb/*.md`: frontmatter `stato` e footer `Connessioni:`;
- copie tradotte: gemello `nome.<lingua>.md` col solo `fonte:`, non sono
  nodi (cfr. `translation`);
- item delle collezioni: frontmatter `ciclo: dev|runtime`;
- task `o2/`: frontmatter `sintesi` e `ciclo`;
- README, CLAUDE, AGENTS, register e indici: nessun frontmatter;
- `o1/plan.md` fa eccezione perché è insieme indice e item corrente del Plan.

La forma dettagliata dei singoli componenti vive nei nodi dedicati (`readme`,
`claude`, `goal`, `world`, `plan`, `tasks`, `verdict`). Questo nodo non la
replica.

## Bootstrap

Ordine di lettura: `README → CLAUDE → nodo pertinente`. Piano, fili, register e
catalogo si aprono quando il lavoro li richiede. La posizione nella root rende
un file reperibile; non implica che debba essere letto in ogni sessione.

Connessioni:

- [cognitive-artifact-design](cognitive-artifact-design.it.md)
- [knowledge-base](knowledge-base.it.md)
- [node](node.it.md)
- [readme](readme.it.md)
- [claude](claude.it.md)
- [goal](goal.it.md)
- [goal-register](goal-register.it.md)
- [world](world.it.md)
- [world-register](world-register.it.md)
- [plan](plan.it.md)
- [tasks](tasks.it.md)
- [verdict](verdict.it.md)
- [pace-layering](pace-layering.it.md)
- [presentation](presentation.it.md)
- [view](view.it.md)
- [system-image](system-image.it.md)
- [adoption](adoption.it.md)
