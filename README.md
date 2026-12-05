# grok-bot-team-playbook

**How I run a team of 40+ Grok Bots as one operation: job search, finance and records, inbox, content, and home-lab ops.**

This is the operating manual, not the code. Anyone can spin up one chatty agent. Running dozens without them duplicating work, forgetting commitments, or quietly burning your usage limit needs structure. These are the rules that survived contact with real use.

## Shape of the team

Bots are grouped into six departments (see [`departments.example.md`](departments.example.md)):

1. **Executive Office and Operations** - a chief of staff bot that coordinates, plus scheduling and communications.
2. **Job Sourcing** - one scanner per job board, then resume matching, vetting and a pipeline tracker.
3. **Inbox and Messaging** - the only bots allowed to read mail.
4. **Finance, Tax and Records** - accounting, subscription guard, account monitors.
5. **Brand, Content and Research** - site, social, explainers, data.
6. **Personal Shopping** - deal and listing watchers.

The roster lives in one Markdown file, edited by a script ([`tools/roster.py`](tools/roster.py)) in the same turn a bot is created, because bots can't see their own sidebar section and a roster that relies on memory drifts.

## The rules

**1. Nothing irreversible without the owner's go-ahead.** No bot applies, pays, sends, submits or signs on its own. Drafts are shown as plain text (To, Subject, full body) and go out only when told to. Money, signatures and clients always route to the human.

**2. Deterministic records, not conversational memory.** Every obligation (bill, renewal, refund, reply owed) is a row in `agent-ledger` with an owner, a due date and an evidence-gated close. Watcher bots feed the ledger; they can't reopen or silently close anything. Anything blocked on the human (a login, a signature, a decision), any renewal, and any deadline inside three days is flagged as high priority and never buried. When the owner decides something, it is recorded in the ledger in the same turn and followed to confirmed-done.

**3. One reader per inbox.** A single bot reads each mailbox and hands work to specialists; several bots never scan the same inbox. Prefer event triggers (a new-message trigger) over scheduled polling wherever one exists.

**4. Lean tokens are a feature.** No broadcast wake-ups; use standing rules and shared skills instead of messaging many bots. Recurring jobs run on the coarsest useful cadence (weekday daytime), stay quiet when there is nothing new, and are audited weekly by a `routine-healthcheck` (`agent-skills`). Mechanical work (extraction, tagging, first drafts) goes to a cheaper model via `llm-offload`.

**5. Deduplicate across agents.** Leads are checked against a shared pipeline register before anyone acts, so two bots never submit the same opportunity twice. When two vendors are legitimately involved, the primary and backup are recorded explicitly.

**6. Hand-offs are files plus a pointer.** Detail goes in an access-appropriate shared file; the message is a one-line pointer. Credentials and private forms never travel in hand-offs.

**7. Bounded blast radius.** Archives and records are read-only by default; each bot gets the narrowest account that does its job; a connectivity bot owns the private network, and other bots ask it rather than fixing it themselves.

**8. Verify before reminding.** A reminder is only sent after the underlying state is re-checked (sent mail, receipts, statements). Nagging about something already done is worse than silence.

## Pipeline pattern: scanners to a human decision

```
board scanners -> dedupe vs register -> resume matching (which variant?) -> vetting (does it pass my tests?)
      -> drafted reply / application -> HUMAN approves -> send
                                  \-> pipeline tracker updates the register from sent mail
```

Scanners only read. A lead gets a client's own requisition id before any outreach. Every stage writes to the register, so status is a lookup, not a conversation.

## Lessons

- A missed renewal taught me more than any design doc: tracking has to be deterministic, and "blocked on the human" has to be loud.
- Fewer, better-scoped routines beat many chatty ones.
- Explicit rules in prompts (and in a shared skill) beat clever prompting, especially for cheaper models.

Built on Grok Bot. Companion repos: `agent-ledger`, `llm-offload`, `agent-skills`, `daily-value-chart`.
