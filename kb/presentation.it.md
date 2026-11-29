---
fonte: 63c74373898320ac7517a0af81b5a6c90d0accb7
---

# Presentation

La presentazione è il **racconto curato dell'artefatto**: un deck principale che
spiega com'è fatto il progetto e perché, a chi lo incontra senza percorrerne le
collezioni. È scritta, non derivata. Se una vista (`view`) traduce una fonte
senza diventarne una seconda, la presentazione è essa stessa una fonte: un
argomento composto, con un ordine, delle tavole e delle omissioni scelte.

## Distinta dalle viste e dall'interpretazione

Due confusioni da tenere fuori.

- **Non è una vista.** Una vista si rigenera e la sua freschezza è un gesto
  meccanico; il deck si scrive, e la sua freschezza è un giudizio: quando
  cambia ciò che racconta, va riletto. Per questo non vive in `view/`, dove
  tutto è generato, ma in `presentation/`: la sorgente `presentation.md` e
  le tavole accanto. La build la rende in `view/presentation.html` e la home
  la linka come voce a sé.
- **Non è uno stadio.** Il racconto dell'artefatto non interpreta i segnali del
  Mondo: tenerlo in `i2/` mescola la superficie curata con le letture che
  attendono riscontro, e fa sembrare interpretazione ciò che è esposizione.
  `i2/` resta alle sintesi che interpretano i segnali.

## Approfondimenti annidati

Il deck principale può aprire sotto-deck, anche su più livelli. La home
continua a offrire una sola voce per la presentazione; ciascun livello deve
permettere di tornare a quello da cui è stato aperto e di raggiungere le viste.
Il builder di dominio verifica che ogni collegamento a un livello abbia una
destinazione e che ogni livello sia raggiungibile dal principale: un riferimento
mancante o un livello orfano ferma la build. Le risorse locali restano chiuse
in `view/` secondo il contratto delle viste.

La sintassi dei collegamenti, i nomi delle pagine e la navigazione sono locali:
una pagina per livello e livelli montati nella stessa pagina sono entrambe
forme ammesse. Il canone non prescrive uno script comune. Le pagine operative
di dominio fuori dalla presentazione restano locali; un collegamento dedicato
nella home canonica attende un secondo caso, oltre a quello di `salute`.

## Fedeltà alle fonti

Il deck comprime: ogni slide sceglie una tensione e ne tace altre. La
compressione è legittima finché ciò che afferma resta riconducibile a una fonte
del repo — un nodo, una sintesi, un register — e non introduce tesi che il
canone non regge. Una tavola che semplifica un concetto deve semplificarlo
nella direzione del nodo, non in quella più raccontabile (`verdict`, «Il
verdetto non può essere più sicuro del materiale»). Il deck non sostituisce le
fonti: chi vuole il dettaglio apre le pagine.

Negli adottanti il deck può essere generato dai dati del repo da un builder di
dominio (`DECK_BUILDER` in `o3/view/project.py`), invece che scritto in
Markdown (`DECK`). Il vincolo va dalle fonti al deck, mai dal deck alle fonti:
il builder legge una fonte curata in `presentation/`, i registri di `i1/` per
le serie e il plan per le scadenze, e non dà forma a una collezione-stadio. Un
builder che legge `i2/` con un contratto di sezioni o di marcature è il segno
dell'inversione: la collezione si scrive per il deck, le letture diventano uno
stampo e i dati si fermano, perché ciò che il deck mostra non si rilegge più
come lettura. Se il deck porta anche una lettura del Mondo, quella resta in
`i2/` con provenienza e ipotesi, e la fonte curata vi rimanda. Dove passa il
confine fra racconto e interpretazione lo decide il repo; la direzione del
vincolo no.

## Forma

Il deck ha un'uscita, perché nessun gesto ovvio riporta alle viste: Alt+frecce
restano al browser, e Reveal rinuncia al salto dei frammenti che i deck non
usano, e un link fisso «← viste» sta in ogni deck. È un frammento comune
(`sources.deck_exit`) che anche un builder di dominio include, e la build rompe
se manca.

Reveal, caricato da CDN senza dipendenze installate: l'HTML si apre via
`file://` e la rete serve solo al framework; per l'uso offline Reveal si
vendorizza. Il deck ha un CSS canonico, `deck.css`, uguale in ogni repo — base
pulita sul tema `white`, titoli con barra d'accento, cover, slide `hero` e
tavola —; le classi di dominio vivono in un CSS locale dichiarato in
`CSS_LOCALI`. Le tavole si citano come `assets/<nome>`, hanno la fonte accanto
al deck e la build le copia in `view/assets/`; una tavola che manca rompe la
build.

HTML e CSS nativi bastano per layout e componenti; SVG inline quando serve
controllo geometrico. Motori di diagrammi come Mermaid introducono parser e
dipendenze runtime sproporzionati per un racconto curato e non fanno parte del
pattern di default. Il PDF per stampa o distribuzione esce dall'export del deck
e non si versiona.

Connessioni:

- [view](view.it.md)
- [view-publishing](view-publishing.it.md)
- [output](output.it.md)
- [interpret](interpret.it.md)
- [verdict](verdict.it.md)
- [project-structure](project-structure.it.md)
- [processing-layers](processing-layers.it.md)
- [affordance-signifier](affordance-signifier.it.md)
