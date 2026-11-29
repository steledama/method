---
fonte: 44daf28ac21c6c2fe0b679b8987c0e6b96513216
---

# Indice dei nodi

Catalogo statico della KB — l'indice interno omonimo di `kb/`, letto on-demand.
I conteggi e i segnali si rigenerano con `o3/kb_tools.py audit`.
[Index in English](kb.md).

## Metodo generale

### Artefatto, conoscenza e manutenzione

- [cognitive-artifact-design](cognitive-artifact-design.it.md) — Hub del metodo:
  design dell'artefatto cognitivo completo per la cognizione condivisa umano-LLM
- [node](node.it.md) — Unità atomica della KB: struttura, naming, frontmatter,
  footer Connessioni
- [knowledge-base](knowledge-base.it.md) — Memoria stabile del progetto e
  interfaccia cognitiva per umano e agente
- [kb-content-typology](kb-content-typology.it.md) — Di cosa parla la KB (≠ a cosa
  serve): quattro regioni — ought/is/macchina/norma della macchina — e il
  baricentro per repo come diagnosi
- [project-structure](project-structure.it.md) — Struttura della root: componenti,
  collocazione, convenzioni e bootstrap
- [adoption](adoption.it.md) — Adottare il metodo in un repo esistente: la
  lettura per funzione nei sei stadi e la tavola di collocazione decisa col
  custode
- [kb-tools](kb-tools.it.md) — Controlli deterministici portabili e confine con il
  giudizio interpretativo
- [method-observatory](method-observatory.it.md) — Meta-analisi dei
  progetti adottanti, da contributi e coordinatori: componenti, strumenti, skill, nodi, salute e task locali
- [cognitive-fidelity](cognitive-fidelity.it.md) — Verifica strutturale, fattuale e
  semantica dell'aderenza al progetto reale
- [translation](translation.it.md) — Lingua canonica e copia gemella derivata:
  perimetro tradotto, impronta `fonte:`, ritardo dichiarato e glossario
- [design-principles](design-principles.it.md) — Principi guida: universali,
  code-based e specifici di progetto

### Fondamenti teorici

- [augmentation-system](augmentation-system.it.md) — La cornice di sistema di
  Engelbart (H-LAM/T) che contiene i giganti: synergism, i quattro means, il
  bootstrap come antenato di dogfooding e meta-ciclo di sviluppo
- [zettelkasten](zettelkasten.it.md) — Metodo Zettelkasten: nodi atomici
  interconnessi, struttura emergente; affinità funzionale con le schede
  edge-notched di Engelbart, senza inferirne una genealogia
- [karpathy-pattern](karpathy-pattern.it.md) — Istanza contemporanea (era LLM)
  della gamba di manutenzione, non pilastro: ingest, query, lint e filing back
- [action-cycle](action-cycle.it.md) — Sei atti tra Goal e Mondo: esecuzione,
  valutazione e prodotti versionati
- [affordance-signifier](affordance-signifier.it.md) — Distinzione di Norman tra
  azione possibile e segnale di dove agire; il metodo applica la distinzione
  alle rese per il lettore umano e per l'agente
- [constraint](constraint.it.md) — La limitazione progettata (guardrail): tipi di
  Norman, presidio strutturale sotto il check riflessivo, l'errore reso
  impossibile o rumoroso
- [agent](agent.it.md) — L'attore che agisce nell'artefatto: dal binomio umano/LLM
  alla popolazione di agenti
- [agent-as-user](agent-as-user.it.md) — L'agente come utilizzatore a pieno
  titolo di skill, prompt, permessi e script: specificità, diniego come
  percezione (vincolo o lacuna), divieto del cartello, criteri di revisione
- [system-image](system-image.it.md) — Triangolo di Norman: l'intero artefatto
  sostiene la comprensione degli agenti; la KB ne è il nucleo formalizzato
- [processing-layers](processing-layers.it.md) — Livelli visceral, behavioral e
  reflective come lente sul ciclo
- [cognitive-artifact](cognitive-artifact.it.md) — Strumento cognitivo esterno
  (Norman/Hutchins): cognizione esperienziale vs riflessiva; naturalezza come
  criterio dell'output
- [cognitive-system](cognitive-system.it.md) — Accoppiamento dinamico (Hutchins)
  tra artefatto, umano e LLM; tripartizione artefatto/sistema/metodo; asimmetria
  degli agenti

### Poli, archi e rappresentazioni

- [goal](goal.it.md) — Gerarchia motivo/goal/operazione (Leontiev): il goal come
  confine aperto di Norman e la KB che lo informa senza generarlo
- [goal-register](goal-register.it.md) — Contratto del polo Goal in root:
  obiettivi, puntatori ai segnali, custodia umana e direzione
  task→obiettivo
- [development-goal](development-goal.it.md) — Il polo Goal del ciclo di sviluppo:
  dimensioni candidate comuni (attrito, autonomia, temporalità) e posizione
  auspicata; il dominio sceglie la gradualità, l'uso verifica le dimensioni
- [world](world.it.md) — Polo su cui il ciclo agisce, distinto dal versionamento
  del supporto; membrana, riflessi i1/o3 e confine fra asset runtime e substrato
- [world-register](world-register.it.md) — Contratto del polo World in root:
  territorio, superfici, provenienza, disponibilità e limiti delle fonti
- [development-meta-cycle](development-meta-cycle.it.md) — Il meta-ciclo che
  modifica la macchina usata dal runtime
- [action-cycle-matrix](action-cycle-matrix.it.md) — Protocollo falsificabile per
  verificare il ciclo negli artefatti
- [output](output.it.md) — Arco di esecuzione dal Goal al Mondo
- [input](input.it.md) — Arco di valutazione dal Mondo al Goal
- [perceive](perceive.it.md) — Cattura i1 rilevante e valenza-neutra del segnale
- [interpret](interpret.it.md) — Interpretazione i2 prima del giudizio di stabilità
- [specify](specify.it.md) — Specifica o2 che rende azioni e vincoli controllabili
- [perform](perform.it.md) — Atto o prescrizione o3 alla membrana del Mondo
- [compare](compare.it.md) — Giudizio i3 rispetto al Goal o triage di un Goal nuovo
- [view](view.it.md) — Disciplina della derivazione: la vista non è una seconda
  fonte, il generatore verifica il contratto tra le sorgenti, l'output non si
  versiona; pagine 1:1, perimetro e compartimento stagno
- [view-publishing](view-publishing.it.md) — Come le viste raggiungono un
  lettore: build minima e deterministica, servizio sulle reti private,
  pubblicazione da commit pulito, sito di gruppo
- [presentation](presentation.it.md) — Il racconto curato dell'artefatto: un
  deck scritto e non derivato, distinto da viste e interpretazioni, fedele
  alle fonti
- [connection](connection.it.md) — Strategie di collegamento tra nodi: inline vs
  footer sempre, inline quando consapevole, e le ragioni della scelta
- [pace-layering](pace-layering.it.md) — Strati a frequenza di cambiamento diversa
  (Duffy, Brand): disaccoppiare ritmi senza confonderli con la funzione

### Sviluppo e governo

- [method-development](method-development.it.md) — I due movimenti (bottom-up e
  top-down) in alternanza e contraddittorio; versioni e contributi
- [session-messaging](session-messaging.it.md) — Canale fra sessioni d'agente
  agnostico rispetto a harness e modello: Herdr, protocollo d'invio e confini
  della delega
- [consent](consent.it.md) — Riconoscere l'autorità già concessa, chiedere consenso
  quando manca e rispettarne lo scope; gemello sul lato verifica

## Componenti della ricetta

- [claude](claude.it.md) — Costituzione operativa per agenti: regole d'azione,
  vincoli e bootstrap
- [readme](readme.it.md) — La bussola dell'artefatto: orienta e punta, non
  immagazzina; ingresso per umano e LLM
- [plan](plan.it.md) — Coda supervisionabile del lavoro futuro: ordine, obiettivi e
  dipendenze
- [tasks](tasks.it.md) — Specifiche operative temporanee dei task sostanziali
  aperti
- [verdict](verdict.it.md) — Giudizio corrente sulle tensioni aperte rispetto ai
  goal
- [git-history](git-history.it.md) — Storia verificabile dei cambiamenti e dei diff
- [skill](skill.it.md) — Capacità ricorrenti invocabili e loro confini rispetto a
  task, nodi e cadenze
- [skill-composition](skill-composition.it.md) — Due livelli di composizione
  delle skill: composta, base e ramo; due regole senza eccezioni, costo
  dell'elenco e misura
- [source-of-truth](source-of-truth.it.md) — Fonti contro cui verificare ciò che la
  KB dice
