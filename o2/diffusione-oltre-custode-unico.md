---
sintesi: "Il metodo esce dal custode unico: deciso il 2026-11-23 che la diffusione è uno scopo del progetto. method si distribuisce con versioni e si adotta da persone sconosciute su repo che il custode non controlla; il segnale dal basso arriva per issue e PR, non più per audit. tt-sviluppo è il primo adottante trattato da estraneo. Restano da dividere pubblicazione e pacchetto versionato."
ciclo: dev
---

# Diffusione oltre il custode unico

## Origine

Fino al 2026-11-13 questo task era «Pubblicazione decisa dal repo»: il repo
dichiara dove si pubblica, l'host tiene una porta sola con uno smistatore
davanti a un servitore per repo e un elenco dei checkout ammessi (proposta
di `nixos` del 2026-10-31, adottata dal custode l'8/11). Quel disegno è
abbandonato e resta in git, con la valutazione punto per punto.

Il 2026-11-13 il custode lo ha ripensato in sessione, partendo dal bisogno
di mostrare la vista di `method` in ufficio. Una seconda vista su `svezia`
sarebbe rimasta indietro rispetto a quella di `deck`, o avrebbe chiesto un
clone separato: la richiesta a `nixos-lavoro` è stata annullata prima di
ogni modifica. La vista resta una, su `deck:8001`, raggiungibile da
`norvegia` via VPN; per l'ufficio basta un inoltro temporaneo da
`norvegia`, atto di `nixos-lavoro` quando servirà.

## La domanda

Il metodo oggi presuppone un custode solo, otto repo quasi tutti locali e
host che lui stesso configura. Che cosa va ripensato se chi lo adotta è
qualcuno che il custode non conosce, con i propri host e i propri repo?

Due superfici lo mostrano già:

- **la pubblicazione delle viste**: oggi è l'host a dire chi serve cosa
  (`kb/view-publishing.md`, «Servizio sulle reti private»);
- **l'osservazione degli adottanti**: `/adottanti` e `o3/adottanti.py`
  leggono un elenco chiuso in `world.md`, via checkout locali e `ssh`.

## Emerso il 2026-11-13

- La pubblicazione è una scelta di chi tiene il checkout: lavorare in modo
  snello sul solo testo, oppure servire la vista, comoda per gli umani ma
  con un carico di build e di servizio.
- Un elenco di host versionato nel repo non regge alla scala: chi clona ha
  i propri host, e i nomi scritti dentro per lui non significano niente.
  Resta l'interruttore locale al checkout, che però è stato non versionato:
  va deciso come renderlo leggibile, per esempio dichiarato dalla resa.
- L'esclusività dell'host esiste contro le rese a versioni diverse. Ogni
  resa parte già da un commit pulito e dichiara il commit che serve: se la
  regola dell'host unico serva ancora è da decidere qui, non prima. Fino ad
  allora il canone resta com'è.
- I ruoli production e standby di `nixos-lavoro`, su cui poggiava
  l'evidenza del vecchio task, non esistono più: `svezia` è il server,
  `norvegia` la postazione di sviluppo.
- L'audit degli adottanti presuppone che il custode possa leggere ogni
  repo. Con adottanti sconosciuti l'osservatorio cambia natura o sparisce.

## Distribuzione

Aggiunta dal custode il 2026-11-20, riflettendo sulla relazione fra
`method` e l'istanza `casa`. È una terza superficie, accanto a
pubblicazione e osservazione: come si adotta il metodo senza essere il
custode. Oggi l'adozione presuppone un checkout `../method` accanto al repo
sullo stesso host, un symlink che legge sempre l'ultima versione del canone
e un'istanza montata a mano copiando struttura, skill e `CLAUDE.md`. Per il
custode, che fa dogfooding, va bene; per un adottante che non conosce la
storia del canone no.

La forma che emerge, da decidere quando il task si riprende:

1. **canone come dipendenza versionata**: un pacchetto installabile con
   builder, gate, nodi e skill, più un plugin per harness (marketplace di
   Claude Code e l'equivalente di Codex). Aggiornare diventa un gesto
   deliberato sulla versione, non un canone che scorre sotto i piedi;
2. **un comando di creazione**: qualcosa come `method init` crea lo
   scheletro dell'istanza (`goal.md`, `world.md`, le collezioni, il file
   d'identità), cioè la sola parte che l'adottante possiede e mantiene;
3. **le skill dal canone**: è il prerequisito, perché non si distribuisce
   ciò che ogni adottante deve poi riscrivere
   ([skill-dal-canone](skill-dal-canone.md));
4. **un gruppo che cresce da solo**: si parte con un'istanza sola e si
   aggiungono membri nel suo `world.md`, il caso minimo che il
   sito di gruppo già regge (`kb/view-publishing.md`, «Sito di gruppo»);
5. **nome e lingua**: [nome-del-progetto](nome-del-progetto.md) e
   [traduzione-inglese](traduzione-inglese.md).

Il symlink resta la modalità di sviluppo del custode e di `method` stesso;
il pacchetto versionato sarebbe la modalità di distribuzione, dalla stessa
fonte. Un fork git di `method` come base delle istanze è stato scartato
([skill-dal-canone](skill-dal-canone.md), «Origine»).

## Decisione del 2026-11-23

Il custode decide che la diffusione è uno scopo del progetto: `method` deve
potersi distribuire con un versioning ed essere adottato da persone che non
conosce, su repo che non controlla. L'impostazione parte subito:

- **`/adottanti` è ritirato**, con la ricorrenza mensile e il filo
  `i3/audit-adottanti.md` (in git): presupponeva di leggere ogni adottante.
  Per casa il «guardare i repo insieme» passa al coordinatore `nixos`
  (task `coordinatore-di-gruppi`, chiuso il 2026-11-24, in git);
- **il canale si rovescia**: non è `method` che va a vedere, sono gli
  adottanti che scrivono, con issue per i segnali e PR per le proposte
  ([canale-in-entrata](canale-in-entrata.md));
- **`tt-sviluppo` è il primo estraneo**: il custode gli toglie la scrittura
  su `method` (fatto il 2026-11-23, resta solo `steledama` fra i
  collaboratori). Le sessioni di lavoro su `svezia` e `norvegia` non
  scrivono più nel canone: aprono issue o PR. Il costo è accettato dal
  custode;
- **versioni al posto di `main`**: il gruppo lavoro legge una versione
  fissata del canone, all'inizio un tag git su cui sta il checkout di
  `method` su `svezia` (atto di `nixos-lavoro`); il pacchetto versionato
  («Distribuzione», punto 1) viene dopo;
- **su `deck` niente cambia**: symlink e dogfooding restano la modalità di
  sviluppo del custode.

## Adozione di `sdr`, 2026-11-29

Il custode fa adottare il metodo a `sdr` (Setup Decision Records), repo
pubblico in inglese che registra le decisioni sulla postazione: è il «perché»
di cui `nixos` è il «come». L'adozione si fa a mano, senza strumento: un
`method init` scritto ora genererebbe skill forkate che lo snellimento e
[skill-dal-canone](skill-dal-canone.md) stanno per cambiare. `sdr` fa da
prova sul campo, e qui si raccolgono i passi e gli attriti che ne diventano
la specifica empirica.

Impostazione inoltrata via Herdr alle sessioni `sdr` e `nixos`:

- in `sdr`, dalla sua sessione: sezione `## Metodo` del README
  (`kb/readme.md`), symlink `method/`, `goal.md`, `world.md`, `CLAUDE.md`;
  le collezioni solo quando servono;
- nessun fork delle skill, o al più `/commit`: `sdr` aspetta il canone
  parametrizzato e intanto fa il ciclo a mano;
- i record di `decisions/` sono i nodi della kb di `sdr`, come concorda il
  custode: la forma esatta (indice, struttura del nodo, rapporto con
  `kb/node.md`) è decisione della sessione `sdr` col custode;
- `nixos` dichiara `sdr` nel proprio `world.md` e lo aggiunge al gruppo di
  casa, col legame `sdr` prescrive, le configurazioni seguono e dichiarano
  le divergenze.

La lingua non si forza: `sdr` resta in inglese e convive per ora con un
canone in italiano. È il primo adottante pubblico in inglese, e il custode lo
legge come motivo per anticipare la traduzione
([traduzione-inglese](traduzione-inglese.md)).

### Esito e evidenze

Adozione minima fatta il 2026-11-29 (`sdr` `cb3c091`): README «Method»,
symlink `method/`, `goal.md`, `world.md`, sezione Method di `CLAUDE.md`;
niente `AGENTS.md`, collezioni, skill né marker. `nixos` dichiara `sdr` come
fonte e membro del gruppo casa (`nixos` `64316c8`). Note riportate dalla
sessione `sdr`, via Herdr e su richiesta del custode.

Forma dei record decisa in `sdr` col custode: i record di `decisions/` sono
i nodi della kb;

- superseding ibrido: rifinitura in place con la storia in git, record nuovo
  solo quando cambia la scelta;
- frontmatter con il solo `status: proposed|accepted|superseded`, al posto
  di `stato`;
- link inline tenuti per i lettori su GitHub, come deviazione dichiarata, più
  il footer `Connections:`;
- catalogo nella lista «Records» del README.

Scheletro copiato a mano, cioè ciò che `method init` dovrebbe generare:
symlink, frase della sezione Metodo, «Disciplina» e il pattern «Signals /
Measurement gap» di `goal.md`, l'apertura delle «Superfici della membrana»
di `world.md`, in `CLAUDE.md` bootstrap, strumenti in `method/../o3/` e
regola Herdr. Tutto tradotto a mano: per un adottante inglese `init` deve
avere i testi nella sua lingua. `CLAUDE.md` preesisteva con regole proprie:
`init` aggiunge una sezione, non genera il file.

Attriti:

1. **`kb_tools` legato all'italiano** (bloccante): riconosce solo `stato:`,
   i suoi valori e `Connessioni:`, scritti nel codice; il profilo
   `kb_tools.toml` non li rinomina, quindi un adottante inglese non passa
   l'audit. Va con la traduzione ([traduzione-inglese](traduzione-inglese.md),
   «Strumenti»).
2. **`status` al posto di `stato`** (bloccante): `kb/node.md` ammette facet
   di dominio _oltre_ `stato`, non al suo posto. Il ciclo di vita di un ADR e
   la maturità di un nodo sono assi diversi; da sanzionare o respingere.
3. **Symlink in un repo pubblico**: su GitHub `method/` è un link pendente e
   il link all'hub è morto per il lettore; `sdr` aggiunge il link a
   `github.com/steledama/method`. `kb/readme.md` presuppone il checkout
   accanto.
4. **Catalogo nel README**: per una kb piccola e pubblica il catalogo è il
   percorso del lettore, contro `kb/readme.md` («senza diventare catalogo»)
   e il catalogo canonico in `kb/`.
5. **Marker obbligato**: `o3/ingresso-adottante.md` chiede
   `i3/allineamento-metodo.md`, contro «collezioni solo quando servono».
6. **Segnali vuoti**: senza `i3/` ogni obiettivo di `goal.md` è un
   «measurement gap»; `init` dovrebbe proporlo come default esplicito.
7. **`AGENTS.md`**: `kb/project-structure.md` lo elenca, l'impostazione no;
   `init` deve dire se è minimo.
8. **«custode» in inglese**: `sdr` usa «custodian»; il glossario della
   traduzione deve fissarlo.

Decisioni del custode, stesso giorno:

- **symlink** (attrito 3): è l'eccezione dei repo di sviluppo del custode su
  questo host, non la forma dell'adozione. Come i repo di lavoro, ogni
  adottante si riferisce al canone a una versione pubblicata, col link al
  repo; il symlink si aggiunge dove si fa dogfooding (`kb/readme.md`,
  «Sezione Metodo negli adottanti»);
- **catalogo** (attrito 4): nessuna eccezione. Il catalogo sta nel register
  del suo stadio e il README vi rimanda; in `sdr` va creato, in inglese;
- **marker** (attrito 5): obbligatorio anche nell'adozione minima, col nome
  inglese `i3/method-alignment.md`. Gli strumenti leggono già entrambi i nomi;
  i marker esistenti si rinominano con la traduzione
  (`o3/ingresso-adottante.md`).
- **chiavi e ciclo di vita** (attriti 1 e 2): `kb_tools` legge dal profilo
  campo di maturità, valori ed etichetta delle connessioni; un ciclo di vita
  come `status` degli ADR può prendere il posto di `stato` quando ne fa le
  veci (`kb/node.md`). La prescrizione per i repo di casa è
  `o3/canone-pubblicato-nel-readme.md`. Resta aperto il link inline dei
  record di `sdr`, deviazione dichiarata che l'audit segnala ancora.

Recepimento in `sdr` (`925fb8b`, `9ffbf42`, `568efc3`): audit pulito salvo
i link inline, marker `i3/method-alignment.md`. La sessione `sdr` riporta
che la prima collocazione, la sola kb in `decisions/`, era la causa degli
attriti; rileggendo il repo per funzione nei sei stadi sono spariti. Ne nasce
il nodo `kb/adoption.md`. Per un repo esistente, `method init` parte dalla
tavola «oggi → stadio → perché», decisa col custode.

Link inline, deciso dal custode lo stesso giorno: non una deviazione da
dichiarare nel profilo, ma una regola generale nuova. L'inline è ammesso con
consapevolezza, e ogni suo target compare anche nel footer, che resta
obbligatorio (`kb/connection.md`, `kb/node.md`); `kb_tools` controlla
l'inline fuori dal footer al posto del vecchio `LINK-INLINE-CORPO`.

Attriti di lingua chiusi lo stesso giorno: il parser del plan, il Goal di
sviluppo e la voce di recepimento del marker accettano l'inglese
(`Cycle`, `Development goal`, `adopted`). Restano aperti:

- la build richiede gli indici `i1/perceptions.md` e `o2/tasks.md` anche
  vuoti, contro «collezioni solo quando servono»: renderli opzionali tocca
  navigazione e pagine delle collezioni, non solo il controllo;
- la maturità per tipo di nodo, quando `sdr` avrà un nodo che non è un
  record.

## Dipendenze

La via è decisa il 2026-11-24: il metodo tiene un ingresso proprio, sito di
gruppo e chat, invece di girare sopra un runtime esistente
([chat-del-coordinatore](chat-del-coordinatore.md)); pubblicazione e
installazione restano quindi materia di questo task. Si lega anche a
[nome-del-progetto](nome-del-progetto.md) e a
[traduzione-inglese](traduzione-inglese.md).

Il 2026-11-14 il custode pone la direzione del coordinatore di gruppi: un
sito per gruppo di
artefatti, non per repo. Per la pubblicazione delle viste è una risposta
parziale, valida finché il custode è uno; la domanda su chi adotta senza
conoscerlo resta qui.

## Criterio di chiusura

Deciso il 2026-11-23 che la diffusione è uno scopo. Il task si chiude quando
le tre superfici sono divise in lavori eseguibili: l'osservazione nel
[canale-in-entrata](canale-in-entrata.md); restano la pubblicazione delle
viste e il pacchetto versionato.

Connessioni:

- [view-publishing](../kb/view-publishing.md)
- [method-observatory](../kb/method-observatory.md)
