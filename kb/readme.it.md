---
fonte: 52d834b30b389ac4c29dba5651e3879b9e0576dc
---

# README

`README.md` orienta umano e agente nel progetto: identità, dominio, poste e
percorsi per approfondire. Risponde a «dove sono e da dove parto?» senza
diventare manuale, catalogo o modello completo.

## Contenuto

Il dominio ha priorità sulla struttura. Dopo nome e scopo, il README rende
comprensibili:

- il Mondo di cui il progetto si occupa;
- i Goal o le tensioni che lo rendono rilevante;
- i percorsi espressi nel linguaggio del dominio;
- lo stato e il cruscotto corrente;
- le porte verso conoscenza, regole operative, fonti e viste.

Il README sintetizza e rimanda. Modello e principi estesi vivono nei nodi, Goal
e World nei register di root, il catalogo in `kb/kb.md`, il lavoro in
`o1/plan.md` e `o2/`, le istruzioni in `CLAUDE.md`. Procedure, flag,
troubleshooting e inventari completi non appartengono alla bussola.

Una sequenza utile, non obbligatoria, è: identità; dominio; percorsi; stato;
Metodo; struttura essenziale; cautele di dominio. La lunghezza non è un criterio
autonomo: conta il rapporto fra orientamento e dettaglio accumulato.

## Sezione Metodo negli adottanti

La sezione `## Metodo` dichiara una volta la dipendenza generale dal canone:

- breve descrizione del cognitive artifact design;
- il canone alla versione adottata: un tag pubblicato di `method`, col link
  al repo che funziona per ogni lettore, anche su un repo pubblico;
- hub stabile `cognitive-artifact-design.md`;
- register locali `goal.md` e `world.md`.

Il symlink `method/` verso `main` è l'eccezione dei repository del custode
che fanno dogfooding sull'host di sviluppo: si aggiunge al riferimento
versionato senza sostituirlo, e chi è mantenuto da altri legge un checkout
fermo sul tag (cfr. `method-development`, «Versioni»).

Il catalogo dei nodi non entra nella sezione né altrove nel README, neanche
per una kb piccola: sta nel register del suo stadio, e il README vi rimanda.

Non elenca i nodi interni del metodo. Altrove un link canonico resta soltanto
quando esprime una dipendenza semantica o operativa reale.

## Criteri di revisione

- nei primi minuti sono chiari dominio e posta in gioco?
- i percorsi partono da intenzioni del lettore?
- struttura e strumenti stanno sottraendo spazio al dominio?
- il file punta alle fonti senza duplicarle?
- concorda con `CLAUDE.md`, `goal.md` e `world.md`?

La revisione riguarda questo quartetto nel suo insieme: alleggerire il README
non serve se il contenuto si riversa in CLAUDE o se le intro dei register
contraddicono la bussola. Le comparazioni correnti e le procedure vive si
scoprono nei rispettivi indici `i2/interpretations.md` e
`o3/prescriptions.md`, senza fissarne qui i nomi.

Connessioni:

- [cognitive-artifact-design](cognitive-artifact-design.it.md)
- [claude](claude.it.md)
- [project-structure](project-structure.it.md)
- [method-development](method-development.it.md)
- [goal](goal.it.md)
- [goal-register](goal-register.it.md)
- [world](world.it.md)
- [world-register](world-register.it.md)
- [design-principles](design-principles.it.md)
