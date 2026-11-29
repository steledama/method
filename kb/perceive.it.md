---
fonte: d86a1652de0ab71abf852aeea7c9131df229206f
---

# Perceive (i1)

Perceive cattura ciò che arriva dal Mondo prima di interpretarlo. Il segnale può
essere feedback a un atto oppure un evento esogeno. La registrazione è
goal-guidata nella rilevanza ma neutra nella valenza: selezionare cosa osservare
non autorizza ancora a dire se sia buono, cattivo o vero.

La cattura persistente è on-demand. Se la fonte resta accessibile e precisa non
serve duplicarla; `i1/` conserva solo materiale effimero o segnali che
richiedono un riflesso stabile. Quando il segnale è stato interpretato e il suo
contenuto è risalito, la copia consumata si elimina dall'indice e dalla
collezione.

Una cattura che rimanda la promozione a un andamento dichiara una soglia
contabile: N casi in M giri o in un intervallo, con la fonte del conteggio
(trailer dei commit, log, altre catture). Il perceive la conta a
ogni giro e, raggiunta la soglia, compie la promozione dichiarata. Una soglia
che nessuno conta, come «quando mostrano un andamento», è un cartello: la
promozione non arriva e i casi restano sparsi nei commit (giro di `salute`,
2026-10-28, sulle anomalie dell'orologio).

Il grezzo che serve alla percezione ma non va versionato può stare in `i1/`,
ignorato da git: snapshot di feed, code di elaborazione, log e trascrizioni
delle sessioni. È locale all'host che lo produce, tenuto con una
retention, e non si pubblica: la vista serve solo i `.md` versionati. Versionata
resta la cattura filtrata, scritta on-demand quando il grezzo porta un segnale
che deve durare. La regola `.gitignore` precede la prima scrittura, perché un
file non ignorato sporca il working tree e confonde il perimetro del commit.
Il grezzo già persistente e raggiungibile altrove non si sposta: si sposta in
`i1/` solo quando lì lo raggiunge chi percepisce.

Fra le percezioni ci sono anche i dinieghi dei permessi. Sono il feedback
dello strumento all'agente: ciascuno si classifica come vincolo voluto,
lacuna o attrito dell'harness, senza assorbirlo come incidente della
sessione (`agent-as-user`).

Connessioni:

- [input](input.it.md)
- [interpret](interpret.it.md)
- [world](world.it.md)
- [goal](goal.it.md)
- [source-of-truth](source-of-truth.it.md)
- [agent-as-user](agent-as-user.it.md)
