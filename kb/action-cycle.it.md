---
fonte: 44ea43b3b73c09e53ce5e3d418a6c5d2a634c943
---

# Action cycle

Il metodo adatta il ciclo d'azione di Donald Norman al sistema umano+LLM che
opera attraverso un artefatto versionato. Tra i poli Goal e Mondo corrono sei
atti:

1. **Plan (o1)** — scegliere la direzione;
2. **Specify (o2)** — rendere concrete azioni e vincoli;
3. **Perform (o3)** — predisporre ed eseguire l'atto;
4. **Perceive (i1)** — catturare il segnale;
5. **Interpret (i2)** — attribuirgli significato;
6. **Compare (i3)** — giudicarlo rispetto al Goal.

Goal e Mondo sono stati ai bordi, non operazioni. I sei atti formano due archi:
`output` scende dal Goal al Mondo come feedforward; `input` risale come
feedback. L'artefatto conserva i prodotti intermedi affinché l'LLM possa
riprendere il lavoro e l'umano possa ispezionarlo.

Le coppie speculari sono ordinate per distanza dai poli: o1↔i3 vicino al Goal,
o2↔i2 al centro, o3↔i1 alla membrana del Mondo. I numeri non si accoppiano
perché i due archi procedono in versi opposti.

Il modello riduce due distanze cognitive. Il _gulf of execution_ separa
l'intenzione dalla possibilità di agire; plan, specifica e prescrizione lo
attraversano. Il _gulf of evaluation_ separa l'esito dal suo significato;
percezione, interpretazione e confronto lo attraversano.

## Risalire prima di scendere

Una notizia del Mondo non tocca plan e task direttamente. Prima si chiede quale
lettura `i2/` la spiega, se la conferma, la smentisce o ne chiede una nuova; poi
quale verdetto `i3/` cambia, contro quale obiettivo. Solo un verdetto mosso
muove coda e task, e la modifica nomina la catena che l'ha mossa. Attraversare
uno stadio non obbliga a scrivere: basta che una lettura e un verdetto
esistenti coprano la notizia, e la modifica li cita. Il salto è un guasto
quando nessuno la copre, perché l'assunto finisce nel task, dove nessun
riesame lo rilegge (`interpret`). Vale per l'umano come per l'agente, e la
spinta a correggere il piano appena arriva una mail, un log o un dato è il
segnale per fermarsi a chiederlo.

Se un anello manca, il lavoro è proprio quello: rendere esplicita
l'interpretazione o la valutazione che il salto darebbe per scontata. È il
contributo più alto dell'agente, ed entro la delega del ciclo lo esercita da
sé, perché una lettura dichiarata con la sua smentita è reversibile e
ispezionabile. L'interpretazione formalizzata porta provenienza, cosa la
smentirebbe e orizzonte: serve a capire la notizia, non a giustificare una
modifica già decisa. Sul Goal l'agente propone soltanto.

La qualità di ogni prodotto si giudica chiedendo se fornisce l'informazione
necessaria al proprio atto. Per le superfici di decisione valgono in particolare
visibilità, feedback, mapping e constraint.

Lo stesso schema opera nel dominio reale e nello sviluppo dell'artefatto. Il
rapporto tra ciclo runtime e meta-ciclo vive in `development-meta-cycle`; la sua
verifica empirica in `action-cycle-matrix`.

## Riferimenti

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Cap. 2 "The Psychology of Everyday Actions" — il ciclo a
  sette stadi, i due gulf e le proprietà cardine della superficie di decisione.
  Provenienza nella sezione fonti del register `world.md`; la copia primaria
  usata per la distillazione non è osservabile nella superficie locale corrente.

Connessioni:

- [goal](goal.it.md)
- [world](world.it.md)
- [input](input.it.md)
- [output](output.it.md)
- [processing-layers](processing-layers.it.md)
- [development-meta-cycle](development-meta-cycle.it.md)
- [action-cycle-matrix](action-cycle-matrix.it.md)
- [system-image](system-image.it.md)
