---
summary: "Le skill del metodo passano da copie forkate negli adottanti a canone parametrizzato, come è già successo ai builder delle viste: ogni repo tiene solo la propria identità in un file locale, e la skill la legge. È anche la condizione perché adottare il metodo costi poco a chi non è il custode."
cycle: dev
---

# Skills from the canon

## Origine

Aperto dal custode il 2026-11-20, riflettendo sulla relazione fra `method` e
l'istanza `casa` (task `coordinatore-di-gruppi`, chiuso, in git).
`casa` adotta il canone come gli altri repo: nodi e strumenti li legge dal
vivo (`method/` è un symlink, builder e gate si lanciano dal checkout del
canone), lo stato è suo. Le skill invece sono copie: circa 1460 righe forkate
al commit `ff9af10` con i soli percorsi adattati, da riallineare a mano con
`/method` a ogni modifica del canone. Lo stesso vale per gli otto adottanti.

Un fork git di `method` come base delle istanze è stato scartato: porterebbe
con sé storia, stato di sviluppo e copie di `kb/` e `o3/`, con conflitti a
ogni merge sui file che entrambi modificano (`world.md`, `goal.md`, plan,
indici) e copie del canone che derivano senza che nessuno lo veda.

## Precedente

Le viste hanno già fatto questo passo: i builder stavano negli adottanti come
copie, ora sono canone e il repo tiene solo `o3/view/project.py`
(`kb/view-publishing.md`, «HTML apribile direttamente e build minima»).

## Decisione del 2026-11-29

Il custode sceglie skill canoniche condivise con profili locali, dopo lo
snellimento. La migrazione deve dimostrare che le estensioni sostanziali di
dominio restano esprimibili, non solo nomi e percorsi; i fork restano in uso
fino al recepimento verificato.

## Forma proposta

- le skill canoniche si scrivono in inglese, la lingua canonica: è la loro
  traduzione, decisa dal custode il 2026-11-29
  ([traduzione-inglese](traduzione-inglese.md), «Urgenza dal 2026-11-29»),
  così gli adottanti recepiscono forma e lingua in un solo passo;
- le skill canoniche sono scritte per un repo qualunque, senza dire
  `method` dove intendono «il repo»;
- le differenze di un repo (nome, Mondo, ricorrenze, eccezioni di dominio,
  strumenti locali) stanno in un file locale versionato, letto dalla skill;
- nell'adottante la skill è un symlink o un wrapper di poche righe verso la
  copia canonica, per ogni harness (`.claude/skills/`, `.codex/skills/`);
- le skill che restano di dominio (`/adottanti` qui, gli eventuali
  equivalenti di gruppo in `casa`) restano locali;
- gli strumenti che leggono gli adottanti accettano già una radice
  (`o3/adopters.py --root`, dal 2026-11-24), come `build.py --root`.

## Evidenze dagli adottanti

- `casa`, 2026-11-20 (segnalato via Herdr): la `/commit` forkata chiude col
  push «autorizzato in `CLAUDE.md`, "Push remoto"», che un'istanza senza
  remote non può fare. Il caso locale si è chiuso lo stesso giorno: `casa`
  ha aperto un remote privato e autorizzato il push (`5ee6e25`). Resta il
  punto generale: avere un remote e un push autorizzato è un parametro del
  repo che la skill canonica deve leggere, non testo da riscrivere nel fork.

## Relazioni

- [snellimento-skill](snellimento-skill.md): viene prima. Questo task
  cambia dove vivono le skill, non quanto sono lunghe, e parametrizza le
  skill già snellite: gli adottanti passano dal fork al canone in un solo
  recepimento, che assorbe anche i tagli;
- [diffusione-oltre-custode-unico](diffusione-oltre-custode-unico.md): un
  adottante che non è il custode non può riallineare fork a mano;
- in `casa`, `o2/parametrizzare-le-skill.md` è il lato dell'adottante.

## Passi e verifica

1. Completare lo snellimento delle skill e conservarne i presìdi.
2. Progettare il contratto del profilo locale includendo fonti, permessi,
   procedure e rami di dominio; confrontarlo con i fork reali.
3. Implementare un pilota e verificare invocazione, precedenza delle regole,
   autorizzazioni ed esiti in almeno un adottante, senza modificare la sua
   coda da qui. Poi predisporre il recepimento secondo il canale del metodo.

Il task si chiude quando il protocollo condiviso e il profilo sono esercitati
sul pilota e il percorso di recepimento è documentato; nessun fork si rimuove
prima della verifica locale.
