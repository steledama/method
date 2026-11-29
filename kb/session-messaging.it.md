---
fonte: a9216c151efece8248234b7625a812b8da901558
---

# Session messaging

Canale con cui una sessione d'agente passa un messaggio a un'altra sessione
aperta, su richiesta del custode. Il metodo lo vuole agnostico rispetto a
harness e modello: la popolazione di agenti comprende Claude Code, Codex e
qualsiasi altro agente in un terminale, e un canale nativo di un solo harness
ne coprirebbe una parte sola, legando il metodo a un fornitore. Lo strumento
corrente è Herdr, il multiplexer di terminali che riconosce gli agenti nei
pannelli e li espone con la CLI `herdr`; gli strumenti di messaggistica
interni all'harness non si usano per questo scopo, anche quando sono
disponibili.

Il messaggio arriva come prompt nel pannello del destinatario: è testo, non
un oggetto strutturato, e la risposta non torna da sola, si legge dal
pannello. Il canale serve quindi a passare un'informazione o una richiesta
puntuale. Una coordinazione che deve durare oltre la conversazione vive nelle
collezioni versionate — un task `o2/`, un filo `i3/`, una cattura `i1/` — e il
messaggio si limita a segnalarla.

Il collegamento non sposta autorità. Il destinatario conserva regole,
autorizzazioni e delega del proprio repository; il mittente non ottiene
permessi nuovi su altri repository, host o atti sul Mondo per il fatto di
poter scrivere in un altro pannello, e non risponde mai al posto del
destinatario a un dialogo di approvazione.

## Protocollo

- l'invio richiede la richiesta esplicita del custode; il messaggio dichiara
  da quale sessione è inoltrato;
- la sessione verifica di essere dentro Herdr con
  `test "${HERDR_ENV:-}" = 1`; se fallisce si ferma e lo riferisce;
- legge `herdr --skill` una volta per sessione e l'help della CLI installata
  per la sintassi corrente;
- ricava il destinatario dal JSON di `herdr agent list`, verificando
  directory, agente e stato; nessun pane ID fisso nelle istruzioni, perché
  gli ID seguono i pannelli e non si riusano;
- legge `herdr agent read <pane-id> --source visible` per confermare che il
  destinatario sia quello richiesto e pronto a ricevere; gli ID di
  conversazione dell'harness e i pane ID di Herdr sono identificatori
  distinti, e un ID di conversazione fornito dal custode si confronta quando
  visibile;
- la lettura `visible` può non mostrare il campo di input del destinatario:
  in quel caso lo si verifica con `--source detection`, e un campo che non
  si riesce a vedere conta come non vuoto;
- se il campo di input del destinatario non è vuoto, il testo può essere un
  messaggio scritto e non ancora inviato, del custode o di un altro mittente:
  un invio lo unirebbe al messaggio o lo farebbe partire. In forma testuale non
  si distingue da un suggerimento dell'harness, che un invio sostituisce. Si
  rilegge il pannello con `--format ansi`. Dove la resa del suggerimento è
  verificata per l'harness del destinatario, un testo con quella resa è un
  suggerimento e si invia; ogni altro testo ferma l'invio e si torna al
  custode. Il criterio segue la resa, non la versione, che per Claude Code
  cambia ogni pochi giorni: il campo di un agente Claude Code conta come
  vuoto se, subito dopo il prompt, il testo è tutto in attributo dim
  (`ESC[2m` … `ESC[0m`); basta un carattere fuori dal dim per fermare
  l'invio. Si riverifica col custode solo quando cambia la resa; l'ultima
  conferma è del 2026-11-03 su 2.1.316, pannelli `nixos` e `method`. Per Codex CLI
  0.163.0, confermata dal custode il 2026-10-25, il campo vuoto mostra il
  suggerimento generico `Ask Codex to do anything` in dim dopo il prompt `›`,
  che un invio sovrascrive; le righe `›` più in alto nel pannello sono
  messaggi già inviati della cronologia, non il campo. Senza verifica vale
  la regola prudente: qualunque testo nel campo di input ferma l'invio. Fa
  eccezione la lettura che arriva senza codici di colore, dove un
  suggerimento e un testo scritto si confondono: in quel caso si invia lo
  stesso. Lo ha deciso il custode il 2026-11-08, su `danea2` (Windows) con
  Herdr 0.9.5 e Claude Code 2.1.319;
- un agente `blocked` ha un dialogo aperto: lo si legge e si torna al
  custode, senza approvarlo;
- invia con `herdr agent prompt <pane-id> "<messaggio>"`; su un agente
  inattivo aggiunge `--wait --until working --timeout 10000`, perché la
  conferma d'invio non prova che il turno sia partito; dopo timeout o errore
  rilegge stato e pannello prima di ritentare, per non inviare due volte;
- se la sandbox blocca il socket di Herdr chiede l'escalation per il solo
  comando necessario.

## Sessione su un altro host

Il custode può aprire con `ssh`, in un pannello dell'Herdr locale, una
sessione d'agente che gira su un altro host. Herdr vede il pannello ma non
riconosce l'agente, perché il processo locale è `ssh`: `herdr agent list` non
lo elenca e `herdr agent prompt` non si può usare. Restano i comandi di
pannello, e il protocollo vale con queste sostituzioni:

- il destinatario si ricava da `herdr pane list`, e l'identità (host,
  directory, agente) si conferma leggendo il pannello con `herdr pane read`;
- il campo di input si verifica con `herdr pane read --format ansi`: la
  sequenza arriva dal terminale remoto intatta, quindi la regola del
  suggerimento in dim vale identica;
- il pannello non è legato all'host: il custode può chiudere la sessione e
  aprirne un'altra, anche su un host diverso, nello stesso pannello. Host e
  directory si rileggono dalla riga di stato prima di ogni invio, non solo
  del primo;
- si invia con `herdr pane send-text <pane-id> "<messaggio>"` seguito da
  `herdr pane send-keys <pane-id> Enter`, e si conferma la partenza del
  turno con `herdr pane wait-output --match <testo>`, che richiede un testo
  o un'espressione da attendere. Se non trova il testo nel tempo concesso,
  lo stato si ricava rileggendo il pannello, non reinviando;
- il testo attraversa SSH a blocchi, e un messaggio lungo può fermarsi a
  metà: il 2026-11-26, da deck a Codex CLI 0.171.0 su svezia, di 3663
  caratteri ne sono arrivati circa 3060, come segnaposti `[Pasted Content
N chars]` da circa 1000 l'uno. Il messaggio resta quindi sotto i 1000
  caratteri e rimanda al contenuto versionato (nodi, file, commit) invece
  di trascriverlo. Prima dell'`Enter` si rilegge il campo finché non
  compare la fine del testo; su un testo incompleto non si invia. Svuotare
  il campo resta al custode, perché il tasto che lo fa (Ctrl+C in Codex e
  Claude Code) a campo vuoto chiude l'agente;
- gli stati dell'agente non ci sono: non esistono `working`, `blocked` né
  `--wait`. Un dialogo di approvazione dall'altra parte non è segnalato e si
  vede solo leggendo il pannello, prima dell'invio e prima di considerare
  chiuso il turno; per Claude Code la fine del turno si ricava dall'assenza
  di `esc to interrupt`, dello spinner e delle chiamate in attesa, con il
  campo di input di nuovo vuoto; l'attesa è un ciclo che rilegge il
  pannello finché la condizione non vale;
- la risposta si legge dal pannello, come nel caso locale.

Il canale fra host va in un solo verso. La sessione remota gira fuori
dall'Herdr del mittente: non ne vede i pannelli e non può scrivergli, quindi
non risponde con un invio, ma lascia la risposta nel proprio pannello, dove
la legge il mittente. Chi apre il pannello `ssh` tiene la conversazione,
mentre l'altra parte risponde soltanto. Un mittente che voglia una risposta
la chiede in forma compatta, da leggere in fondo al pannello. Nella
lettura, i blocchi lunghi compressi dall'harness remoto non si espandono.

Il canale permette anche di lavorare su un repository che sull'host del
mittente non ha checkout. La sessione remota legge, valuta e verifica nel
proprio checkout, con le proprie regole, e il mittente ne riceve l'esito
senza tenere un clone parallelo, che invecchierebbe e duplicherebbe
l'autorità. Le domande che servono a confrontare o a decidere si inviano di
sola lettura e lo dichiarano. Un atto sul repository remoto resta della
sessione remota e del suo custode.

Il collegamento attraversa un host ma non sposta autorità: la sessione remota
conserva regole e delega del proprio repository e del proprio host. Primi
invii riusciti il 2026-11-09, da `nixos` su norvegia a una sessione `bi` su
svezia. Il 2026-11-12, da `nixos` su deck a una sessione su norvegia nel
repository di lavoro, il canale è stato collaudato come accesso a un
repository senza checkout locale: confronto delle versioni con gli host di
casa e valutazione dell'effetto di una cadenza di aggiornamento sul server.

## Nel repository adottante

`CLAUDE.md` tiene una sezione breve che rimanda a questo nodo e aggiunge la
clausola locale: quali deleghe del repository il collegamento non estende
(produzione, rilasci, invii, host, altri repository). Il protocollo non si
copia: vive qui e si aggiorna una volta sola.

Connessioni:

- [agent](agent.it.md)
- [consent](consent.it.md)
- [claude](claude.it.md)
- [cognitive-system](cognitive-system.it.md)
- [tasks](tasks.it.md)
- [verdict](verdict.it.md)
- [agent-as-user](agent-as-user.it.md)
