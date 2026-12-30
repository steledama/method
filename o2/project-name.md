---
summary: "Choose a proper name for the project in place of `method`: short, in Pali, drawn from salute's KB. Domains, GitHub, package registries and namesakes were checked on 2026-11-13 for six candidates and a variant: `phassa` was the least occupied, `sati` saturated. The custodian chooses, also with the logo in mind; trademark research remains."
cycle: dev
---

# Project name

## Origin

On 2026-11-13 the custodian requested a name other than `method`: short,
concise, in Pali, drawn from the `salute` KB, the first adopter and the project
of origin. The project occupies the same space as Hermes Agent and OpenClaw;
the custodian wants to avoid the latter's chain of renamings. The choice is
also to be made with whoever designs the logo.

## Decision of 2026-12-03

The custodian pauses the choice (`p1`): name, domain and logo are the
project's identity package, the last thing to decide, to be proposed
with conviction once the project is mature, not before. The real deadline
is the first publication of the versioned package
([beyond a single custodian](beyond-single-custodian.md)): until then a rename
touches the custodian's repos and some tags, after it names published to
people and registries. The 2026-11-13 checks are a snapshot: steps 2-4 redo
them when the pause ends.

## The OpenClaw lesson

Three names in one week in January 2026:

- **Clawdbot → Moltbot** (January 27): «Clawd» sounds like «Claude» and
  Anthropic's lawyers requested a change.
- **Moltbot → OpenClaw** (January 30): the second name was chosen quickly,
  without trademark research; the third followed research and domain purchases.
- During the transition scammers occupied old accounts and launched fake tokens.

Sources agree on the sequence, not the extent of Anthropic's pressure. Four
rules follow:

1. Avoid names sounding like existing brands in the same sector.
2. Research trademarks before announcement, not after.
3. Secure domains, GitHub organization and package names before announcing.
4. Make one change, all at once.

## What was checked

On 2026-11-13, for each candidate:

- **Domains** `.com .org .dev .app .ai .io .sh` by registry queries (RDAP),
  `.it` only through DNS records. «Registered» does not say whether it is for
  sale or its price; «available» applies at the time checked.
- **GitHub**: the account with that name and most-starred namesake repositories.
- **Packages**: PyPI, npm, crates.io.
- **Namesakes**: web search for companies and products, especially software
  and AI. Search was limited to US results.

Registered trademarks (EUIPO, UIBM, USPTO) were not searched: the step
OpenClaw skipped remains open here.

## Candidate results

### phassa — least occupied

In the salute KB, `contact`: the meeting of object, faculty and consciousness,
the mental event enabling knowing.

- Domains: `.dev .app .ai .io .sh .it` available; `.com` and `.org` registered,
  without pages.
- GitHub: `phassa` account exists but is empty and inactive since 2022; one
  namesake repo, no stars.
- Packages: available on PyPI, npm and crates.io.
- Namesakes: no company or product found.

Limits: double `s` and `h` are easy to miss when dictated; people unfamiliar
with Pali may not know how to pronounce it.

### vicara — partly occupied, in our sector

In the KB, sustained application (`vicāra`) anchors the mind to its object.

- Domains: `.dev .app .sh` available; `.com .org .ai .io .it` registered.
- `vicara.io` is an active «Vicara — AI Product Strategy» site.
- GitHub: `vicara` account empty and inactive since 2015; `vicara-hq` belongs
  to an Indian gesture-device startup; a `vicara` repo describes an AI Scrum
  partner for solo developers (4 stars).
- Packages: available on PyPI, npm and crates.io.

Limit: two small namesakes directly in AI for developers.

### sati — strongest meaning, most crowded

In the KB it is memory that prevents the practice's object and orientation
from being forgotten: the meaning closest to what the method does.

- Domains: all eight registered.
- GitHub: `sati` account empty and inactive since 2016.
- Packages: occupied on PyPI (topographic image statistics) and npm
  (anti-captcha); available on crates.io.
- Namesakes: several meditation apps, a «Sati AI» meditation product, Sati
  Technology Inc (Florida healthcare AI software), a Thai mental-health support
  app, and `cascade-protocol/sati`, trust infrastructure for AI agents (17
  stars).

Limits: difficult to own as a name or find by search. Sanskrit `satī` also
means widow burning: that association did not emerge in the search, but may
be immediate to an Indian reader.

### satima — sati variant, investigate further

`satimā` means one endowed with sati in the canonical foundations formula. It
is absent from the salute KB.

- Domains: `.dev .ai .io .sh` available; `.com .org .app .it` registered.
- GitHub: `satima` account exists; no notable namesake repository.
- Packages: available on PyPI and npm.

Namesakes were not searched.

### sanna — reject

In the KB, perception (`saññā`) applies a mark for recognizing an object again.

- Domains: all registered except `.sh`.
- Packages: occupied on PyPI and npm.
- Namesakes: `sanna-ai/sanna`, trust infrastructure for AI agents, and
  `sannabot`, an AI voice assistant; also a common Nordic given name.

### magga — weak

«Path», the literal translation of _méthodos_; salute's KB mentions it only in
Italian.

- Domains: all registered except `.sh`.
- GitHub: `magga` belongs to an active person.
- Packages: available on PyPI and npm.

### kammannata — available everywhere, but not a name

In the KB, mental wieldiness (`kammaññatā`). All domains, GitHub and packages
were available; ten letters, difficult to remember and spell.

## Agent assessment

On the collected facts, `phassa` alone passes the four rules: no namesake, five
useful domains available, packages available. `sati` wins on meaning but gets
lost: it could neither be protected nor found. `vicara` is a possible fallback
with the risk of two AI namesakes. These findings are dated snapshots, not
current availability or trademark clearance.

Hermes shows a shared name can work, but has the Nous Research brand behind
it; a project starting from zero needs its own name more.

## Logo ideas

- `phassa`: three elements meeting at one point (object, faculty, consciousness;
  in the method, World, artifact, agent).
- `sati`: keeping present, the thread not lost.
- `vicara`: staying on the object, an orbit or returning cycle.

## Cost of change

`method` appears in the `/method` skill, the remote repository, the canonical
references and every adopter: nine in `world.md` on 2026-12-03. Since
2026-12-23 home and work adopters read `main` through their `method/` symlink,
on two live checkouts, `luna` and `svezia`, so the rename touches both. The
`bi` checkout of the only other person using the method stays at a tag
([world](../world.md)): for that one the rename also needs a release whose
notes carry the prescription. It should happen once, after the final choice.

## Steps

1. The custodian chooses a shortlist, also with the logo designer.
2. Search trademarks for the shortlist (EUIPO, UIBM, USPTO), in software
   classes.
3. Search namesakes for `satima` if it remains shortlisted.
4. Once a name is chosen, register domains, create the GitHub organization and
   reserve package names before announcement.
5. Open the rename task (repository, symlink, skill, adopter prescription).

## Completion criterion

The custodian has chosen the name, trademark research has found no conflicts,
domains and accounts are secured, and the rename task is open; or the custodian
has decided to keep `method`, with the reason.

## Sources

- [Business Today, Clawdbot's third name](https://www.businesstoday.in/technology/news/story/the-lobster-sheds-its-shell-for-the-third-time-as-clawdbot-becomes-openclaw-513650-2026-01-30)
- [AlternativeTo, Clawdbot becomes Moltbot](https://alternativeto.net/news/2026/1/trending-open-source-ai-agent-clawdbot-rebrands-to-moltbot-after-pressure-from-anthropic)
- [Easton Dev, OpenClaw renaming history](https://eastondev.com/blog/en/posts/ai/20260204-openclaw-rename-history/)
- [Toolradar, OpenClaw and Hermes Agent compared](https://toolradar.com/blog/openclaw-vs-hermes-agent)
- [Village.ai, Sati Technology](https://village.ai/company/sati-technology)
- [CB Insights, Vicara](https://www.cbinsights.com/company/vicara)
