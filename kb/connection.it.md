---
fonte: 0079f0f2ed7766b578478512e2c9b129a14f3f21
---

# Connection

La connessione è il modo in cui un nodo si apre alla rete della knowledge base.
In markdown può essere espressa con due strategie: link inline nel corpo del
testo o link raccolti a fondo nodo in una sezione finale dedicata. La scelta non
è puramente estetica: cambia il modo in cui si scrive, si legge e si naviga la
rete, sia da parte di un umano che di un LLM.

Inline: il link appare nel punto esatto in cui il concetto viene menzionato. Il
lettore viene segnalato del collegamento nel contesto in cui è rilevante. Il
testo acquista il ritmo di una rete ipertestuale navigabile subito. Il costo è
la frammentazione visiva: il corpo del nodo diventa più difficile da leggere
come prosa, lo stesso nodo può apparire più volte creando rumore, la lista
completa dei vicini non è mai visibile in un colpo d'occhio.

Footer: tutte le connessioni raccolte in una sezione finale dedicata, separata
dal corpo del nodo. Il corpo diventa prosa pura, leggibile senza interruzioni;
la sezione Connessioni è l'interfaccia esplicita del nodo verso la rete. Il
costo è la perdita del contesto immediato: il lettore deve spostarsi in fondo
per sapere verso dove può navigare. Questo costo è basso per un LLM (che legge
l'intero nodo in una passata) ma più sentito per un umano che legge scorrendo.

Le due strategie non si escludono. Il footer è l'interfaccia del nodo, e resta
obbligatorio: rende visibile l'insieme delle connessioni ed è la base dei
controlli deterministici (backlink, orfani, deduplica, rinominazioni).
L'inline è una scelta consapevole che si aggiunge al footer, quando il
contesto del collegamento conta per chi legge. Pesa soprattutto per un lettore
umano che scorre, per esempio un repository pubblico letto su GitHub. Il
percorso «comprendi, poi naviga» è una scelta d'interfaccia, non una
descrizione universale di come pensano umani e LLM, e non giustifica da solo
un divieto. L'ordinamento per rilevanza richiede giudizio.

Inline:

- il contesto del link è nel testo (si sa perché è collegato)
- navigazione immediata durante la lettura
- stesso target può apparire più volte (rumore visivo)
- lista vicini non leggibile a colpo d'occhio
- manutenzione manuale costosa per l'umano

Footer:

- corpo del nodo leggibile come prosa pura
- interfaccia del nodo esplicita e scannable
- manutenzione delegabile all'LLM (deduplica, ordina)
- coerente con la struttura a rete: prima comprendi il nodo, poi valuti i vicini
- il contesto del link non è esplicito nel testo

Regole del progetto:

- ogni nodo ha la sezione finale Connessioni, con tutti i suoi vicini
- un link inline è ammesso e il suo target compare anche nel footer: il
  controllo è deterministico
- l'inline serve quando la ragione del collegamento sta nella frase: una
  definizione alla prima menzione, una fonte, un rimando che spiega un perché
- si linka la prima menzione, non ogni ripetizione, e si evitano catene di
  link in una prosa densa; un nodo che si legge bene senza inline ne resta
  senza
- il rimando in backtick («cfr. `node`») resta una forma legittima, quando
  basta nominare il vicino
- le connessioni nel footer sono deduplicate
- le connessioni puntano a filename relativi nello stesso folder quando sono
  nodi della stessa KB
- i link cross-folder tra kb/ e altre directory sono evitati nei nodi
- README può linkare liberamente ai nodi perché è un indice, non un nodo
- `o2/` può linkare a `kb/` con percorso esplicito quando serve contesto
  operativo
- le rinominazioni richiedono aggiornamento dei link e audit

Ordinamento:

- prima i nodi più direttamente necessari alla comprensione
- poi i nodi di contesto o metodo
- evitare elenchi troppo lunghi se il nodo non dialoga davvero con tutti i
  target
- un nodo senza backlink è un segnale da valutare, non automaticamente un errore

Connessioni:

- [cognitive-artifact-design](cognitive-artifact-design.it.md)
- [zettelkasten](zettelkasten.it.md)
- [node](node.it.md)
