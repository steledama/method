# Prescriptions

Indice della collezione `o3/`: lo **stadio o3** del ciclo, l'atto versionato e predisposto sul Mondo runtime. Il significato dello stadio vive nell'atomo [perform](../kb/perform.md). Il Mondo runtime di `method` sono gli adottanti: l'o3 di `method` è il **runbook di propagazione** — la ricetta, per repo, che porta un adottante al canone nuovo. Lo esegue il `method` dell'adottante: o3 prescrive, method compie l'atto ([action-cycle](../kb/action-cycle.md)). Una prescrizione nasce quando un segnale i1 ([perceptions](../i1/perceptions.md)) è stato valutato e ha prodotto un cambio di canone; resta finché gli adottanti del custode non l'hanno recepita nei loro marker. Per un adottante mantenuto da altri fa fede la versione che dichiara: adottare un tag vuol dire recepirne le prescrizioni (`kb/method-development.md`, «Versioni»). La fetta di skill che mantiene lo stadio è lo scope `perform` di [exec](../.claude/skills/exec/SKILL.md).

## Divisione del lavoro

`method` prescrive il canone **fino ai propri concetti**; l'adottante personalizza l'**ultimo miglio** contro il suo stato reale.

- qui vivono il _cosa_/_perché_ e la ricetta nel lessico del metodo, più i touchpoint per-repo che `method` già conosce — come **indizi da verificare in loco**, non ordini alla lettera;
- la mappatura sui file veri (path, nomi, struttura) la fa il `method` dell'adottante, che legge il repo aggiornato: è il checkpoint di [cognitive-fidelity](../kb/cognitive-fidelity.md) — il modello che `method` ha di un repo è una fotografia dell'osservatorio e può derivare, quindi non va pre-cotto dove il rappresentato cambia;
- una prescrizione si **personalizza per repo** (un file dedicato) solo quando l'applicazione diverge davvero tra adottanti; finché la differenza è solo _quali_ file esistono, un runbook unico con note per-repo basta.

## Contenuti

Le prescrizioni recepite da tutti gli adottanti escono dall'indice: la
loro storia è in git.

- [English tool names](english-tool-names.md) — the tools, the marker and
  the deadlines profile take English names; the old names stay as shims
  (`adottanti.py`, `canone.py`, `prescrizioni.py`, `scadenze.py`,
  `traduzioni.py`, `ultimo_giro.py`) until every adopter has adopted it.
- [Canone pubblicato nel README](canone-pubblicato-nel-readme.md) — la
  sezione Metodo punta al canone a una versione pubblicata, col link al
  repo; il symlink è l'eccezione del dogfooding; il catalogo sta nel
  register del suo stadio.

## Procedure

Runbook permanenti che `method` esegue su se stesso come osservatorio, non
ricette da far recepire agli adottanti: restano finché servono.

- [Ingresso di un adottante](ingresso-adottante.md) — il coordinatore del
  gruppo verifica l'adozione locale e aggiunge il nuovo repo ai membri;
  `method` registra la voce di territorio. Nessuno dei due governa la coda
  del nuovo repository.

## Strumenti

Gli **esecutori deterministici** del ciclo di sviluppo (`ciclo: dev`): agiscono
sull'artefatto, non sul Mondo runtime — l'omologo runtime negli adottanti
code-based sono gli `scripts/` di dominio. Vivono qui in `o3/` perché il Perform
è il loro stadio: prescrizioni eseguibili invece che narrative.

- `kb_tools.py` — nucleo dell'audit della KB. Comandi: `audit`,
  `backlinks <nodo>`, `orphans`, `readme`, `migration`, `terms`, `facets`,
  `tasks`, `inventory` / `coverage`. Il report di `audit` è una diagnosi i1 su
  stdout. Con `--root DIR` verifica un altro repo, che dichiara il proprio
  profilo in `o3/kb_tools.toml` e i controlli di dominio in
  `o3/kb_domain.py`. Quello di `method`, `kb_domain.py`, controlla che ogni
  strumento di `o3/` sia registrato in questo indice. Test:
  `python3 -m unittest discover -s tests -p 'test_kb_tools.py'`; il controllo
  di dominio in `test_kb_domain.py`.
- `kb_profile.py --root .` — profilo quantitativo comune e manifest di
  `kb/`: dimensioni, maturità, esclusioni e impronte dei nodi; esce con codice
  1 per stati/frontmatter invalidi, 2 per corpus non leggibile. Non verifica
  fatti o fonti. Test: `python3 -m unittest discover -s tests -p 'test_kb_profile.py'`.
- `translations.py check` — allineamento delle copie gemelle `nome.<lingua>.md`
  al sorgente (cfr. [translation](../kb/translation.md)): esce con errore per
  copia senza sorgente o senza `fonte:`, segnala senza fermare quelle
  indietro; `fonte <file>` stampa la riga da scrivere nella copia. Lo lancia
  il gate di `/commit`. Test: `python3 -m unittest discover -s tests -p 'test_translations.py'`.
- `deadlines.py` — il controllo di scadenze e ricorrenze del plan
  ([plan](../kb/plan.md), «Controllo di scadenze e ricorrenze»). Test: `python3 -m unittest discover -s tests -p 'test_deadlines.py'`.
- `last_round.py` — l'ultimo giro e l'ultimo `Prossimo:` del repo corrente,
  senza grafie da quotare. Test in
  `tests/test_last_round.py`.
- `adopters.py` — lettura in sola lettura degli adottanti dichiarati in
  `world.md`: `stato`, `log` e `show` dell'interfaccia col canone. Con
  `--root DIR` legge i membri dell'istanza di un gruppo, per il suo
  coordinatore; chi è dichiarato su un altro host non si legge, e per lui fa
  fede la versione. Test:
  `python3 -m unittest discover -s tests -p 'test_adopters.py'`.
- `prescriptions.py` — `verifica <nome>` dice quali adottanti hanno recepito
  una prescrizione, `chiudi <nome>` la toglie quando l'hanno recepita quelli
  leggibili da qui, mentre per chi è fuori host fa fede la versione: l'unico
  atto in `o3/` delegato al ciclo. Con `--root DIR` un coordinatore verifica
  i propri membri, senza chiudere. Test:
  `python3 -m unittest discover -s tests -p 'test_prescriptions.py'`.
- `canon.py` — la storia del canone letta da un adottante al posto di
  `git -C`, in sola lettura. Test:
  `python3 -m unittest discover -s tests -p 'test_canon.py'`.
- `commit_gate.py` — il gate deterministico di `/commit`: `prima` formatta e
  lancia i controlli del profilo `commit_gate.toml`, `verifica` confronta il
  working tree prima dello staging, `dopo` controlla i trailer. Test:
  `python3 -m unittest discover -s tests -p 'test_commit_gate.py'`.
- `skill_tools.py` — misure e controlli deterministici sulle skill e sui
  permessi, senza giudizio ([skill](../kb/skill.md)). Test:
  `python3 -m unittest discover -s tests -p 'test_skill_tools.py'`.
- `chat/` — la chat del sito di gruppo, in sviluppo
  ([chat del coordinatore](../o2/chat-del-coordinatore.md)):
  - `prova_acp.py` — il client ACP della prova del 2026-11-14: lancia
    `claude-agent-acp` o `codex-acp` in una cartella, manda prompt scritti in
    anticipo e risponde alle richieste di permesso, con un log JSON Lines.
    Senza test, perché parla con un adattatore esterno;
  - `serve.py` — il server della chat, solo su loopback:
    `python3 method/../o3/chat/serve.py --istanza <checkout dell'istanza>`,
    porta 8100. Rende `chat.html`, apre sessioni nei repo del gruppo
    (l'istanza e i membri di `## Membri` con un checkout accanto) e rifiuta
    `Host` non di loopback e `Origin` estranee;
  - `acp.py` — una sessione ACP per la chat: lancia l'adattatore, traduce il
    protocollo in eventi numerati e tiene in attesa le richieste di permesso
    finché il custode non sceglie; nessuna risposta automatica;
  - `chat.html` — la pagina: scelta di repo e harness, messaggi in streaming,
    chiamate di strumenti, piano, permessi col diff, modi dichiarati
    dall'adattatore. Test di `serve.py` e `acp.py`, con un adattatore finto:
    `python3 -m unittest discover -s tests -p 'test_chat.py'`.
- `view/` — i builder delle viste, lanciati da questo checkout per ogni repo (canone,
  cfr. [view](../kb/view.md)):
  - `build.py` — **unico entrypoint**: `python3 o3/view/build.py` verifica i
    contratti fra le fonti, rigenera pagine, deck, home e asset in `../view/`,
    rimuove ciò che non produce più, formatta con Prettier e chiude col
    presidio del compartimento stagno (nessun URL emesso esce da `../view/`).
    Costruisce in una cartella temporanea e tocca `../view/` solo a esito
    riuscito; `--check` verifica senza scrivere, `--publish DIR` pubblica da
    un commit pulito. È Python per girare anche sugli host Windows;
  - `repo_root.py` — la root del repo da rendere: con `--root DIR` i builder
    di questo checkout rendono un altro repo, che in `o3/view/` tiene solo
    `project.py` e i moduli di dominio (`python3 method/../o3/view/build.py
--root .` dall'adottante). Test:
    `python3 -m unittest discover -s tests -p 'test_repo_root.py'`;
  - `publish.py` — la pubblicazione da commit pulito chiamata da
    `build.py --publish`: fonti esportate con `git archive`, una cartella
    per versione, puntatore `current` scambiato solo a build riuscita,
    `status.json` con l'ultimo tentativo, lock col PID e richiesta accodata.
    Test: `python3 -m unittest discover -s tests -p 'test_publish.py'`;
  - `project.py` — l'unico file che ogni repo tiene in proprio: sigla, lingua,
    colore d'accento (scritto in `view/assets/theme.css`), descrizioni degli
    stadi sulla home, sorgente del deck,
    CSS di dominio ed esclusioni dal perimetro;
  - `sources.py` — libreria condivisa: parsing di plan, task e register,
    contratti plan × o2 e i3 × goal, Pandoc e resa del deck; non si invoca
    direttamente. Test dei contratti del plan: `test_direzione.py` (la
    `## Direzione`), `test_legenda.py` (indici `w`/`p` contro le chiose) e
    `test_ricorrenze.py` (la sezione `## Ricorrenze`); `test_uscita_deck.py`
    l'uscita dal deck, frammento comune e controllo della build;
  - `build_pages.py` — le pagine 1:1 di `goal.md`, `world.md` e delle sei
    collezioni, allo stesso path del repo, con la navigazione comune, i link
    riscritti sul perimetro e le immagini copiate accanto. Regressioni:
    `python3 -m unittest discover -s tests -p 'test_build_pages.py'`;
  - `build_system_image.py` — la home statica minimalista: register in
    sintesi, un collegamento primario per stadio, il deck come voce a sé;
  - `serve.py` — serve la sola `../view/` sulle reti private:
    `python3 o3/view/serve.py`, porta 8000, Ctrl-C per chiudere; il servizio
    permanente dell'host privilegiato lancia lo stesso script con `--port`;
    con `--publish-root DIR` serve la versione pubblicata e `/_stato`, e
    senza versione valida esce con 3 (`--check` fa solo il controllo);
    con `--gruppo BASE --istanza NOME` serve il sito di gruppo.
    Solo libreria standard, niente dotfile né elenchi di cartella;
  - `gruppo.py` — il sito di gruppo: legge i membri dalla sezione
    `## Membri` del `world.md` di un'istanza (la build li rende in
    `../view/gruppo.json`) e compone a richiesta la home del gruppo dalle
    viste pubblicate dei membri. Test:
    `python3 -m unittest discover -s tests -p 'test_gruppo.py'`;
  - `assets/` — i CSS canonici, copiati in `../view/assets/`: `page.css`
    per le pagine, `system-image.css` per la home, `deck.css` per il deck.

Ogni file di `../view/` ha una sorgente canonica; il generatore verifica i
contratti fra sorgenti ([view](../kb/view.md)):

- `../view/<path>.html` ← `../<path>.md`, per `../goal.md`, `../world.md` e
  ogni `.md` delle sei collezioni;
- `../view/presentation.html` ← `../presentation/presentation.md`, con le
  tavole copiate da `../presentation/`;
- `../view/index.html` ← titolo di `../README.md`, intro dei register
  `../goal.md` e `../world.md`, configurazione degli slot; le collezioni le
  _collega_, non le rende;
- `../view/gruppo.json` ← sezione `## Membri` di `../world.md`, solo in
  un'istanza di gruppo.

`view/build.py` e `kb_tools.py audit` sono il controllo minimo dopo
modifiche strutturali.
