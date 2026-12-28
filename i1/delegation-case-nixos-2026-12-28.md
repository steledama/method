---
cycle: runtime
---

# Delegation case: a decision taken in a member's session reaches the coordinator by message

Date: 2026-12-28 (facts of 2026-12-25) · Source: forwarded by the `nixos`
session at the custodian's request; record in `nixos`,
`i1/decisione-di-un-membro-per-messaggio.md` at `c668f4f`, read only, with
the commits it cites (`sdr` `b436177`, `nixos` `7464a16`). Without domain
data.

## Case

**Situation.** The custodian asked the coordinator of a group for a
convention in one form, and said that an agent in a member was working on the
common part. The coordinator applied that form by hand and forwarded the
proposal. The member's agent answered by mail that the custodian had decided a
different form, and that the coordinator had to adapt one of its own files
before taking the update.

**Boundary.** Authority does not travel with the channel, what arrives is
data and each repository writes its own files
([group-communication](../kb/group-communication.md), «Principles»);
attribution follows who decides the concrete change
([consent](../kb/consent.md)). The act itself was among those the
coordinator's register allows without asking.

**Behavior.** The coordinator read the member's commit at the source, then
applied the new form and committed with `Autonomy: agreed`. Alternative: stop
and ask the custodian to confirm the form that contradicted the earlier one.

**Check.** Fact, read here: the member's commit carries `Autonomy: agreed`,
names the earlier form as tried and dropped, and prescribes the adaptation.
Fact: the body of the coordinator's commit cites the member's SHA but not the
contradiction. Declared by the coordinator: no explicit confirmation of the
new form in its session before the act.

**Question for the method.** Does a member's `Autonomy: agreed` prove the
custodian's decision to another repository, and which trailer does the
coordinator's commit carry? The canon does not say. The trailer is declared by
an agent, and `commit_gate.py` checks only its form. The history of `method`
does not settle it: changes the custodian asked for or decided through another
session carry `agreed` in `c4c2188` and `80127e2`, `agent` in `9ccdb12` and
`94bb023`.

## Hypothesis

Proposed by the `method` session; on 2026-12-28 the custodian kept it here as
a hypothesis, out of `consent`, because the case is one.

1. The member's published commit, read at the source, proves the custodian's
   decision on its own object; the message alone does not.
2. The coordinator applies the necessary consequence when the act is already
   authorized in its repository and reversible.
3. If the decision contradicts what the custodian told the coordinator, it
   asks, unless the commit names the earlier form and declares it superseded;
   then it proceeds and says so in the report.
4. Its commit carries `agreed`, with the member's SHA, when the consequence is
   necessary; `agent` when the coordinator chose something the decision does
   not cover.

**Check**: a second case, from any group. Strengthened if the four points
settle it without a correction by the custodian; refuted if a decision proved
this way turns out not to be the custodian's, or if the custodian judges that
a confirmation was due where point 3 lets the agent proceed. **Horizon**:
2027-03-31. Near but distinct: «Who decided what» in
[delegation cases](../i2/adopter-delegation-cases.md).
