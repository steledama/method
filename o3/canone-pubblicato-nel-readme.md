---
cycle: runtime
---

# Canone pubblicato nel README

La sezione Metodo del README di un adottante si riferisce al canone a una
versione pubblicata, con il link al repository di `method`, così si legge
anche da chi non ha il checkout accanto, per esempio su un repo pubblico.
Il symlink `method/` su `main` resta, ma è l'eccezione dei repository del
custode che fanno dogfooding sull'host di sviluppo, e si aggiunge al
riferimento versionato senza sostituirlo (`kb/readme.md`, «Sezione Metodo
negli adottanti»). È emerso adottando `sdr`, il primo adottante pubblico
(`o2/diffusione-oltre-custode-unico.md`, «Adozione di `sdr`»).

La stessa revisione fissa il catalogo dei nodi nel register del suo stadio,
senza eccezioni: il README vi rimanda e non lo ospita.

## Recepimento nell'adottante

1. Nella sezione `## Metodo` del README aggiungere il link al repository
   pubblicato di `method` e la versione letta: il tag, oppure `main` via
   symlink per i repo di sviluppo del custode, dichiarandolo come tale.
2. Il link all'hub `cognitive-artifact-design.md` deve funzionare anche senza
   symlink: puntarlo al repository pubblicato, o affiancarlo a quello locale.
3. Se il README ospita il catalogo dei nodi, spostarlo nel register del suo
   stadio e lasciare nel README il rimando.
4. Registrare il recepimento nel marker secondo `/method`.

## Criterio di recepimento

La prescrizione è recepita quando il marker dell'adottante ha una voce che
nomina `canone-pubblicato-nel-readme` come recepita, con lo SHA del commit di
recepimento, e la sezione Metodo del README porta il link al canone
pubblicato. La verifica la fa
`python3 o3/prescriptions.py verifica canone-pubblicato-nel-readme`.

Questa prescrizione non autorizza atti su repository altrui: la recepisce il
`/method` di ciascun adottante.
