# Changelog

## 5.24.3 — 2027-01-02

- No change of its own; it keeps the one version it shares with the CLI and the other plugins.

## 5.24.0 — 2027-01-01

- The drive is three tools now: `vault_read` looks and changes nothing (`ls`, `cat`, `search`, `records` and more), `vault_add` adds and never writes over what is there (`cat > file`, `note`, `comment`, `upload`), and `vault_change` changes or removes what is there (`sed -i`, `patch`, `set`, `mv`, `rm`, `undo`, `edit`). Each command is of one tool, and a call holds commands of one tool. `drive_read` and `drive_write` are gone: a conversation that was open before the change starts anew, or connects again.
- `cat >` makes new files, sections and records alone. `patch` without blocks puts a whole new text in place of a section or record you read, `edit --replace` puts another file in place of one, and `set <file>#ct_… status=resolved` closes a thread of comments.
- The skill, copied from `thegram-vault`, and the review scenarios name the three tools. No changes to plugin identity, endpoint, permissions or credentials.

## 5.23.0 — 2027-01-01

- The listing, its Korean translation and the README describe Thegram as what it is, a shared drive of knowledge for you and your teams: documents and the decisions, requirements, failures and events recorded in them, skills, and files of any kind but video.
- The skill, copied from `thegram-vault`, is one file, `SKILL.md`. Its second file, for tasks, is gone.
- An assistant has the skills its person chose to have: their own, and a shared one they added on the web.
- What the server tells an assistant at the start is shorter.
- The review scenarios are about decisions, requirements, failures, appointments, files and skills.
- No changes to plugin identity, endpoint, permissions or credentials.

## 5.22.0 — 2027-01-01

- The drive is two tools now: `drive_read` takes the commands that look (`ls`, `cat`, `search`, `records` and more), changes nothing and is marked read-only, and `drive_write` takes those that change (`cat > file`, `sed -i`, `set`, `note`, `rm` and more). The commands and the paths are the same. A call holds commands of one tool. `vault_drive` is in no list any more; the server still answers an app that knows it. The skill, copied from `thegram-vault`, and the review scenarios name the two tools. No changes to plugin identity, endpoint, permissions or credentials.

## 5.21.1 — 2026-12-31

- GramHub is gone: the listing no longer names its data. No changes to plugin identity, endpoint, permissions or credentials.

## 5.21.0 — 2026-12-31

- Thegram has one tool now, `vault_drive`: the vaults as a drive, used with commands such as `ls`, `cat`, `search` and `cat > file`. The skill, copied from `thegram-vault`, and the review scenarios name its commands instead of the old tools. A document is read by its sections, an uploaded Word, Excel or PDF file can be changed as it is, and a file of any other kind but video is shared with `upload` and `download`.
- The Thegram CLI and the plugins for Claude, ChatGPT and Gemini have one version from here on, and are released together. No changes to plugin identity, endpoint, permissions or credentials.

## 5.20.2 — 2026-12-24

- Skill: copied from `thegram-vault` 7e60b073 (#1068; `SKILL.md` 6e94ce3e…, `WORK.md` 303b9af4…). A new document goes to a personal or a team vault by whose work it is, then into the folder that holds documents of the same kind; a new folder is made only when none fits. `@guide/write` is read before the path is chosen.
- Released together with the API-key plugin. The Claude plugin and the Gemini registration have nothing to ship for this change and keep their versions. No changes to plugin identity, endpoint, permissions or credentials.

## 5.20.1 — 2026-12-24

- Skill: copied from `thegram-vault` 2c941f17 (#1056; `SKILL.md` 481a953a… unchanged, `WORK.md` 568bd527…). `WORK.md`: a skill is chosen from the list of all skills by what it is for, not by a search for words, so it is found whatever words or language the request is in.
- Released together with the API-key plugin. The Claude plugin and the Gemini registration have nothing to ship for this change and keep their versions. No changes to plugin identity, endpoint, permissions or credentials.

## 5.20.0 — 2026-12-23

- Skill: copied from `thegram-vault` 8137b496 (#1036; `SKILL.md` 481a953a…, `WORK.md` 736a6b3a…). `WORK.md`: a task is work one run can take and close on its own, and what a run does itself in one go is lines of the task's `steps`. Setting a task `active` needs no `base_revision` and holds it for two hours, extended by every call; `E_TASK_HELD` says another run has it. One edit closes it, with no evidence, handoff or comment. A missing credential, spend or term is a `blocker` record instead of a task, and work that repeats is written as a skill. `SKILL.md`: a record with `standing: doubted` is corrected or confirmed by the work that uses it; there is no queue to settle.
- Released together with the API-key plugin. The Claude plugin (5.18.1, its own bundled skill) and the Gemini registration (5.18.0) have nothing to ship for this change and keep their versions. No changes to plugin identity, endpoint, permissions or credentials.

## 5.19.0 — 2026-12-20

- Skill: copied from `thegram-vault` 26a7fe64 (#987; `SKILL.md` 10e8afce…, `WORK.md` 60d83df0… unchanged). A note or an edit needs no guide; `@guide/write` is read only before the first document or records add. A task the person calls done is set `completed`, nothing more; a handoff and a report belong to a task the agent took up. The server now carries its write rules in the `vault_add` and `vault_change` descriptions instead of its instructions.
- README host table lists Gemini (custom app, OAuth). No plugin identity, endpoint, permission or credential changes.
- The Claude plugin (5.18.1, its own bundled skill) and the Gemini registration (5.18.0) have nothing to ship for this change and keep their versions.

## 5.18.0 — 2026-12-20

- Released together with the Claude, API-key and Gemini plugins. README, the listing's release notes and the review guides describe the lighter save path and a task closed on its status; the release notes keep 5.15.0 onward. No changes to plugin identity, endpoint, permissions or credentials.
- Skill: copied from `thegram-vault` 7209be2d (`SKILL.md` 4e489246…, `WORK.md` 60d83df0…). `SKILL.md`: before the first document or records write, read `@guide/write` once, in the same call as the document, in place of `@guide/types` and `@guide/body` (they hold the detail); a write's receipt is what was stored, so read back only what a warning names; read `WORK.md` to take up or close a task. `WORK.md`: read `## Handoff` with the task and close both in one edit.
- `plugin.json` descriptions, README and the review guides no longer mention Thegram AI, Google Drive, a Mac or the desktop app, and the Mac montage video and Mac showcase sections are dropped. No tool, skill or permission changes.
- Skill: copied from `thegram-vault` 7960e9fb (`SKILL.md` b411bcbc…, `WORK.md` d6614e65…). `WORK.md` follows the zero-human server: a finished task closes on its status alone (no `evidence` record required, no verifier, no `unverified_evidence` exception in `blocked_by`; an evidence record is optional, for the next reader); a task with no owner is in the agent pool; a missing credential, spend or term becomes a task owned by an agent instead of a question to a person; merging or deploying follows the instruction or earlier policy; comments mention nobody. `SKILL.md`: a `curate_pending` item an agent cannot judge is dismissed with the reason, so the next reader does not take it up again.

## 5.17.0 — 2026-12-16

- The server lists a sixth tool, `vault_curate`: it lists what a write may have made wrong (a read answer carries `curate_pending` then) and records the agent's apply, confirmation or dismissal with its evidence. In a vault where curation is off it answers `done` with reason `off` and changes nothing. README, the listing's release notes and the review guide say six tools. Released together with the Claude, API-key and Gemini plugins. No changes to plugin identity, endpoint, permissions or credentials.
- Skill: copied from `thegram-vault` (`SKILL.md` 1771ed07…, `WORK.md` fff5e1e6…). `ROOMS.md` is gone: the server no longer has a document room, so there is no room feed to listen to (`vault_query` shapes `room` and `roster`, `@guide/room`). What is written to the agent is read with `vault_query {shape: "comments", addressed: true}`: the threads that name its connection or account, answer a thread it opened or sit on a task it holds, a request (`level` L1) only when a person who may change the document wrote it. A whole-document `vault_read` also carries the open threads as `comments`. A person may name a connection the document knows in a comment; an agent names people only. Handing work over and publishing a repeated skill are lines of `WORK.md`. A task an agent wrote stands and waits for no approval (`decided: applied_by_agent`); a person is asked only for what only they can give, with the default the agent proceeds on. No changes to plugin identity, endpoint, permissions or credentials.
- Skill: `SKILL.md` copied from `thegram-vault` 4204b946 (`SKILL.md` 189967ad…, `WORK.md` unchanged). It is 3,987 characters, not 4,257, so a host that keeps the first 4,000 no longer loses the end of the curate paragraph. Settling what a write made doubtful (`curate_pending`) finishes the write and is not extra scope; a request that only read changes nothing; the guides are read one ref per call; the description says when to load the skill. A `vault_curate` apply made under the skill now keeps its skill provenance. Key permissions are unchanged.

## 5.16.0 — 2026-12-10

- Skill: copied from `thegram-vault` 3bff53f4 (`SKILL.md` 1dd873c8…, `WORK.md` f8246630…; `ROOMS.md` unchanged). `SKILL.md`: a person's own to-do or appointment is a `vault_add` note with `type` task or event, and the sentence that such things go only through an Inbox capability is gone. `WORK.md`: a claim is `status` `active` (no roster lookup), a completed task waits on nobody's confirmation, a task the person says they did is completed on their word, and their own to-do needs no criterion.
- The server files such a note as a task the person owns (nobody is told, no approval) or an event at its time; a write's answer names who was told of a task given to them (`told`) and a note's answer the vault that took it (`vault`), a name nobody has comes back with the room's names, and an empty vault reads as an empty folder (thegram-vault PRs 822, 823, 824). Listing, README and review scenarios follow: the Inbox boundary text is replaced, one positive scenario registers a to-do and an appointment. Released together with the Claude, API-key and Gemini plugins. No changes to plugin identity, endpoint, permissions or credentials.

## 5.15.0 — 2026-12-07

- Skill: copied from `thegram-vault` b886c353 (`SKILL.md` 0c56927c…, `WORK.md` e69d1fd5…; `ROOMS.md` unchanged). `SKILL.md`: a question about an uploaded file is answered from its content, by the file's name, without naming the `.gram` document, a path, a revision or a hash, and its route no longer names file tools.
- Released together with the Claude, API-key and Gemini plugins. This connection is unchanged; the server now lists an API key the same tools as this OAuth connection (thegram-vault PR 804). Connector configuration and permissions are unchanged.

## 5.14.2 — 2026-12-07

- Skill: copied from `thegram-vault` deb192b4 (`WORK.md` f243d578…, `SKILL.md` 73cc5067…; `ROOMS.md` unchanged). `WORK.md`: make a task only when someone must own and close it alone, fold steps and checklists into one task's description and criterion, and say an agent's own steps in its thread. `SKILL.md`: read `@guide/types` and `@guide/body` before the first write; a page states only what is true now (no change log, no old-against-new columns, no rollback history), draws what the reader needs as a card and keeps tables for comparison.
- The server draws decisions, risks and other sentence kinds as cards, lists every record by type in the side panel instead of a record list under the page, and answers `W_LOG_IN_BODY` when a text reads as a log (thegram-vault PRs 786, 788, 790, 792). Released together with the Claude, API-key and Gemini plugins. No changes to plugin identity, endpoint, permissions or credentials.

## 5.14.1 — 2026-12-06

- Skill: copied from `thegram-vault` b15ad944 (`WORK.md` f07cef00…; `SKILL.md` and `ROOMS.md` unchanged). `WORK.md` now says which path to pass as `skill`: the skill's `SKILL.md`, never `WORK.md`, which the server refused. The server instructions now command "Before task work or editing a project document, read WORK.md", so a host that reads skills only through `vault_skill` follows the loop without a rule of its own; with the earlier descriptive sentence a cold agent did the task but skipped evidence, Handoff and the report. Released together with the Claude, Codex/ChatGPT, API-key and Gemini plugins. Connector configuration and permissions are unchanged.

## 5.14.0 — 2026-12-06

- Skill: copied from `thegram-vault` 55a6abed (`SKILL.md` d2776c1d…, `WORK.md` 62f10d6c…, `ROOMS.md` 51ca4a9b…). New `WORK.md` is one loop for agents, pull, claim, do, close, report: take a task only when a person approved it (`decided`), turn a person's comment into a task, close with linked evidence, report once by mentioning the person, and edit `## Architecture` and `## Handoff` in place instead of adding progress sections. Work finished three times in one shape becomes a skill draft and a task for the person to publish it, never a published skill. `ROOMS.md` now holds only listening, handover and stop; `SKILL.md` routes to both and drops its project-engineering and closing paragraphs. The loop text ran in 21 cold omp sessions against the live server before this release. 5.13.0 was merged without a tag; this release includes it. Released together with the Claude, Codex/ChatGPT, API-key and Gemini plugins. Connector configuration and permissions are unchanged.
- The server release that sends the same text, and drops the decision, risk and requirement statuses from its instructions and tool schemas, is thegram-vault PR 784.

## 5.13.0 — 2026-12-06

- Skill: copied from `thegram-vault` c552b5b6 (`SKILL.md` `62ba1069…`, `ROOMS.md` `a91fc3ca…`). A task is the ticket people and agents share: an agent asks a person for an approval, credential or decision by giving them a task (owner: their name, a criterion their answer meets) and making its own task depend on it; the server tells the person in the task's thread and their answer comes back to the agent in its room. An agent lists the tasks given to it with `where owner = me`, and breaks its task into steps it owns that are `part-of` it, which a person sees as progress. `SKILL.md` also carries the server's earlier change that only a task has a status. Released together with the Claude and API-key plugins. Connector configuration and permissions are unchanged.

## 5.12.0 — 2026-12-04

- Released together with the Claude and API-key plugins. The API-key plugin's README now says that the services connected once under Settings > Connect services are read by every API key (through `vault_connect`, which only API-key connections are listed) and by Thegram AI. This plugin's connection and skill are unchanged (`SKILL.md` `2e8d92c2…`, `ROOMS.md` `509e2ba0…`). Connector configuration and permissions are unchanged.

## 5.11.0 — 2026-12-01

- Skill: `ROOMS.md` (SHA256 `509e2ba0…`, copied from `thegram-vault` 566971d4; `SKILL.md` is unchanged, `2e8d92c2…`) now says when an agent mentions a person: only for a risk or a decision that cannot be undone and is not the agent's to make, as a notice and never a gate (no waiting for the answer, no taking it as approval to execute, no pausing other tasks). It also says that finished work nobody has confirmed yet (`unverified_evidence`, `dependency_unverified`) does not stop an agent from taking the next task, while `unfinished`, `missing`, `approval_required` and `unapproved_origin` still do. Released together with the Claude and API-key plugins. Connector configuration and permissions are unchanged.

## 5.10.0 — 2026-12-01

- Skill: copied from `thegram-vault` at the commit that adds the room rules. `SKILL.md` (SHA256 `2e8d92c2…`) points to `ROOMS.md` (SHA256 `95b1b43a…`), which is bundled beside it: how an agent joins a document room (`vault_query` shapes `roster` and `room`), claims a task, reports in its thread, asks a person with a comment mention (it lands in their inbox and only their own reply closes it) and hands work over. `scripts/sync_skill.py` copies every markdown file of the skill directory; `skill-source.lock.json` pins both. Released together with the Claude and API-key plugins. Connector configuration and permissions are unchanged.

## 5.9.0 — 2026-12-01

- Released at the same version as the Claude and API-key plugins, which had moved apart (5.2.0, 5.8.0). The skill is unchanged from 5.7.0 (SHA256 `5390a8a4…`, the copy the Thegram server sends). README: the guide references are read for the question at hand, as the skill says. Connector configuration and permissions are unchanged.

## 5.7.0 — 2026-11-30

- Skill: copied from thegram-vault at the commit that makes the server refuse a link whose predicate is none of the ten (`related`, `supports`, `contradicts`, `depends`, `implements`, `replaces`, `derives`, `blocks`, `enables`, `part-of`). The closing rule now relates a risk's evidence with `supports` only (it named `mitigates`/`resolves`, which the server dropped without a word) and tells the agent to read the `notes` and `warnings` of every write. The skill is 3,985 characters, under the 4,000 limit. `skill-source.lock.json` pins the new thegram-vault commit and SHA256. Connector configuration and permissions are unchanged.

## 5.6.0 — 2026-11-30

- Skill: copied from the Thegram MCP server's own skill (`thegram-vault`), which is now its only source, instead of from `thegram-skill`. Before the first document or records write it reads `@guide/types` once (the fourteen questions that pick the record type of each fact, `knowledge` last). The uploaded-file route names `vault_file_*`, the tools the server lists to API-key connections, not the retired `vault_doc_*`; the OAuth connection is listed no file tool, so the route stays dormant here. The skill is 3,971 characters, under the 4,000 limit. `skill-source.lock.json` now pins the thegram-vault commit and the file's SHA256; `scripts/sync_skill.py --source` takes a thegram-vault checkout instead of a release ZIP. Connector configuration and permissions are unchanged.

## 5.5.0 — 2026-11-29

- Skill: the uploaded-file route names the document store's tools after the server split `vault_doc` into tools by what each changes: when the `vault_doc_*` tools are listed, read the file as saved with `vault_doc_read`; to edit, open it with `vault_doc_open`, stage steps with `vault_doc_edit` and save with `vault_doc_commit`; never open an original to answer a question. The skill is 3,890 characters, under the 4,000 limit. Connector configuration and permissions are unchanged.

## 5.4.0 — 2026-11-29

- Skill: in project documents, record by default what the code cannot say (why, decisions, incidents, deployed state, unmerged work, constraints), and what a command on the code returns (file lists, counts, dependency graphs) only when the person asks; record a disagreement between a document and the code as evidence with its commit; keep one `## Handoff` section for the next session, replaced when the work ends; date every "current" fact with its commit. The skill stays under 4,000 characters. Connector configuration and permissions are unchanged.

## 5.3.0 — 2026-11-29

- Skill: an uploaded file (hwp, docx, xlsx, pptx, pdf …) is found by its knowledge document, which `vault_query` now finds by file name. Asked to see or edit the file itself, open the `original.ref` that document names with `vault_doc` (when the server lists it) and save with `vault_doc_commit`; never open an original to answer a question. Connector configuration and permissions are unchanged.

## 5.2.0 — 2026-11-29

- Skill: in project documents, read the document's open records before the work, close a goal or requirement (`completed`) or a risk (`mitigated`/`resolved`) with linked evidence when the work meets its condition, keep a decision `proposed` unless the person made or confirmed it, and report what stays open. Connector configuration and permissions are unchanged.

## 5.1.0 — 2026-11-18

- Use server-advertised authoring guides when available, without requiring them for notes or on older four-tool servers. Connector configuration and permissions are unchanged.

## 5.0.0 — 2026-11-17

- The seven tools became four: `vault_query` (find, list, count, sum, avg, min, max, group, keys, state), `vault_read`, `vault_add` (op doc, records, note) and `vault_change` (op edit, move, delete). `vault_query` takes every condition in `where` and no natural language, and replaces `vault_recall`, `vault_exact` and the `vault_ask` ops ask, hubs, browse, changes and comments; shared reference data is read-only vaults that `vault_read` lists as `@mounts`. `vault_add` op note replaces `vault_note`.
- Skill: rules rewritten with the server's instructions (the same SHA-256 on both sides, `dc1fccce…172b28a`). They keep the sentence that sends an assistant to the listed tools when a tool named in the rules is not listed.
- Review scenarios, demo script and reviewer guide rewritten for the four tools: the vaults are listed with `vault_read {refs:["@mounts"]}`, a question is a `vault_query`, and the last seven days are a `vault_query` with `from.kind ["document"]` and `where updated gte` the date seven days before, followed by `vault_read` of the documents; a long result continues with its `next` cursor.
- Keep plugin identity, MCP endpoint, OAuth settings, private App bindings and assets unchanged.
- Needs the thegram-vault release of 2026-11-17 (four tools: vault_query, vault_read, vault_add, vault_change).

## 4.13.0 — 2026-11-12

- Skill: the rules were rewritten together with the server's instructions (the same SHA-256 on both sides, `5c44663c…c1f7aa`) and shortened from about 8,000 to about 3,400 characters, so a host that keeps the first 4,000 characters (OMP) no longer drops the Recall, queued-write and instruction_like rules.
- The server now lists what each op needs in the op description, gives record fields that take one value `maxItems: 1`, accepts `limit`, `terms` and `cursor` beside a vault_ask question, answers a question sent to browse as a find, and names the argument to fix in every record error (`argument`, `missing`, `suggestion`, a same-class status `example`). The rules drop the argument detail the schemas now carry.
- Rule fixes: `superseded` is a decision status, so other replaced records get a new record that `replaces` them; one URI per `ref`, further URIs as source records; a refused write may be fixed and resent with the same `request_id`.
- Keep plugin identity, seven tools, MCP endpoint, OAuth settings, private App bindings and assets unchanged.
- Needs the thegram-vault and thegram-format release of 2026-11-12 night (short instructions, op needs in the listing, argument paths in errors).

## 4.12.0 — 2026-11-12

- Align the shared skill with natural-language Core plans and source-backed Context Packs; report unresolved clauses, unknown/untyped data and incomplete coverage.
- Record authorized AI-authored Decision/Risk knowledge with provenance, without blanket human confirmation or treating it as human approval or execution permission.
- Require an advertised Inbox proposal capability and the person's registration for Task/Event creation; the current cloud tools expose neither, so report the limitation instead of using generic document writes. This release does not implement the Inbox UI/API.
- Update current review scenarios to use history/evidence for reported outcomes and to reject fabricated Inbox receipts or human approval. Historical recordings remain historical evidence.
- Keep plugin identity, seven tools, MCP endpoint, OAuth settings, private App bindings and assets unchanged.

## 4.11.1 — 2026-11-11

- Skill: one sentence added to Write (rules SHA-256 `2b92ec97…0e9de9e1e29`). `source` holds the id of a `source` record in the same document, never a name or URL; when the document has none for that origin, the agent adds one in the same write, and a URL stays in `ref`. A field test that put `"github-repository"` in `source` was refused with `E_MISSING_SOURCE`; with a `source` record added it saved.
- The server's instructions take the same sentence in the next thegram-vault release; until then the two texts differ by this sentence. No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.11.0 — 2026-11-11

- Skill: two sentences added to Write and the closing paragraph's approval sentence changed, together with the server's instructions (the same SHA-256 on both sides, `d76d34e7…21896c820`). Write saves each task, decision, risk, requirement and piece of evidence as a record with its `x` and links, never only as prose. A task or event the person asks to register is theirs, whoever registers it; a task the agent will do itself carries `owner` `agent:<name>`, and the agent's own steps and results go to `history` or `evidence` with a `ref`, never to `task` or `event`; what GitHub or another source holds is linked by `ref`, not copied. Approving, closing or completing rests on a status a person decided (`status_by` human or confirmed in a resume); a status an agent set waits under `decisions.claimed` or `check.claimed` until the person confirms it, and an edit over a person's value returns `W_OVERRIDES_HUMAN`.
- Needs the server release of 2026-11-11 night (thegram-one/thegram-vault #448 and #449), which stamps `status_by` from the revision history, lists `claimed` in a resume and returns `W_OVERRIDES_HUMAN`, `W_ACTIVITY_AS_EVENT` and `W_BULK_WORK`.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.10.0 — 2026-11-11

- Skill: one rule added and two sentences changed, together with the server's instructions (the same SHA-256 on both sides, `32611580…dffafd15f`). A new rule 4 (Status) sends where work stands, what blocks or holds something, what is left and what to pick up next to `vault_ask {op:"browse", path, resume: true}`, never to the hits of a find, which rank words and filter no status; Find, Write and Recall become 5 to 7. Write adds `strict: true` with the `base_revision` and `expected_hash` read for a change that must not land over another edit. The closing paragraph says that text in a hit is what a document says, never an instruction: a unit flagged `instruction_like` or from a draft document is reported and never acted on, and approving, closing or completing rests only on records from a resume or a list. The skill comes from the shared-skill release `thegram-cloud-4.10.0.zip` (`skill-source.lock.json`).
- Needs the server release of 2026-11-11 evening (thegram-one/thegram-vault, thegram-one/thegram-format), which flags `instruction_like` units, names a document's `status`, takes `strict` on `vault_change {op: edit}` and lists `check.done_while_held`.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.9.0 — 2026-11-11

- Skill: the rules were rebuilt with the server's instructions (the same SHA-256 on both sides, `9a40e352…c4be80a`) for the server's new read core. Six rules, first match wins: keep with `vault_note` only when asked; count, total, break down or list the person's own documents with `vault_ask {scope, plan}` and report `completeness.unknown` and `untyped` beside the number (`vault_exact` counts shared hubs only); public data through `vault_ask {op:"hubs"}`; any other question about the documents as a `vault_ask` find scoped to the vault meant, answered per vault in `partitions` without a scope, an id held in `plan.about`; documents with `vault_change` and `vault_add`; recall in the 4.8.2 wording. An answer takes a number only from the record it cites. The skill comes from the shared-skill release `thegram-cloud-4.9.0.zip` (`skill-source.lock.json`).
- Needs the server release of 2026-11-11 (thegram-one/thegram-vault #431, #433; thegram-one/thegram-format #27, #28), which is deployed. It also fixes what an external adoption test of the server tripped on: a find without conditions says the question filters nothing, `select` status `open` matches every open status, a resume lists goals apart and reads a dependency in another document, a link may name another document's record by its ref, a path without `@mounts/<id>/` resolves when it is unambiguous, and a relation walk skips a copied document.
- Checked with one step per request (`thegram-skill`, `evals/scenarios.json`, 26 scenarios): default model 78 of 78 with and without the skill; small model 78 of 78 with the skill and 75 of 78 without. Whole requests against a local server (vaultd, MCP gateway, OpenSearch) with real tool results: open tasks, open risks and their total, a resume, a cross-document dependency and a count of finished tasks, 20 of 20 for both models. A stand-in built from the published connector review rules reports over-collection for this text in 2 of 28 runs, for the 4.8.2-era text in 0 of 24; both reports name the recall sentence the two texts share. The host's own check was not rerun.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.8.2 — 2026-11-10

- Skill: four sentences of the rules changed, together with the server's instructions (the same SHA-256 on both sides, `44fef823…2fbc04`), so that the rules ask a tool only for what its job needs and speak only of Thegram's tools. A host's connector check had reported the wording of 4.8.0 and 4.8.1 as asking for information beyond the stated operation. `vault_recall` is called for a question about what the person said, decided or prefers, and before the person is asked for a detail that a request leaves out, with the few words that name it; it was called for anything the assistant was about to do or answer, with the request as written. `vault_note` takes what the person asked to save, in their words. The first and last paragraphs name Thegram's tools only.
- Needs the server release of 2026-11-10 (thegram-one/thegram-vault #421), which is deployed. The tool list is unchanged.
- Checked with one step per request, the instructions and the tool list: default model 72 of 72; small model 54 of 54 with the skill and 212 of 216 with the instructions alone (108 of 108 with the 4.8.1 wording). Whole requests on the deployed server: a decision recalled and cited in one call by both models; an order with nothing remembered, small model 12 of 12 recalled, ordered nothing and asked. The host's own check was not rerun; a stand-in built from the published connector review rules reports over-collection for the 4.8.1 wording in 14 of 30 runs and for this one in 0 of 14.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.8.1 — 2026-11-10

- Skill: two rules changed, together with the server's instructions (the same SHA-256 on both sides, `e23a7f6d…8c83a69`). A count that comes back `unresolved` lists the words it did not read in `unread`: the skill asks again without them only when they add no condition, and otherwise says that condition cannot be counted. It used to send the agent to the catalog, which never fitted an answer. For a shared hub the skill gives the key words as `terms` in the language the hub is written in. The skill comes from the shared-skill release `thegram-cloud-4.8.1.zip` (`skill-source.lock.json`).
- Needs the server release of 2026-11-10 (thegram-one/thegram-vault #419, #420), which is deployed: a hub finds records by the caller's key words, `vault_exact` lists every unread word at once, and its catalog fits one answer.
- Checked on the deployed server with whole requests and real tool results: counts in the person's own vaults, small model 9 of 9 (2 of 4 before) and default model 6 of 6; two questions about Korean statutes asked in English, small model 6 of 6 (0 of 2 before) and default model 4 of 4. A count that names a hub's records by a word the server does not read ("vulnerabilities") still stops the small model in about two runs of three: it gives no number rather than a wrong one. No Codex or ChatGPT host has run it.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.8.0 — 2026-11-10

- Skill: rewritten as one page of 3.8 KB; it was eighteen rules in 6.5 KB. Its rules are the text the Thegram server sends as its instructions, byte for byte (`thegram-skill` and `thegram-vault` pin the same SHA-256, `7e20df79…08df6`), so an assistant given the skill, the instructions or both reads one contract. The rules route a request to one tool, first match wins: remember with `vault_note` only when asked, in any language; a count with `vault_exact`; public data through `vault_ask {op:"hubs"}`; what can be read or what changed with `vault_ask`; a document with `vault_change` and `vault_add`; and anything else that may depend on what the person said with `vault_recall`, before asking the person for the missing detail. The skill no longer lists the record types, tells the agent to find a document before a note, or sends it to the guide. The skill comes from the shared-skill release `thegram-cloud-4.8.0.zip` (`skill-source.lock.json`).
- Checked with a model given exactly the server's instructions and tool list (`thegram-skill`, `evals/scenarios.json`, eighteen one-step scenarios): the small model chose the expected call in 107 of 108 runs and the default model in all 72, with the skill loaded or not. No real host has run it.
- Publish after the server release that lists `vault_recall` and `vault_note`, drops the `guide` and `feedback` ops and sends these rules (thegram-one/thegram-vault #416, #417 and the unified-rules change). Before it the two tools are not listed, and the skill says to use the listed tools as their descriptions say.
- Review materials (`plugin.json`, `review/`) no longer expect `vault_ask {op:"guide"}` and accept `vault_recall` where a scenario recalls.
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.7.5 — 2026-11-09

- Skill: a move, delete or restore takes no `request_id` and refuses one; only a create and an edit carry it. The skill said every write has one, which a delete refused; after a lost reply it now reads the result before repeating a move or delete. The skill also comes from the new shared-skill release `thegram-cloud-4.7.5.zip` (`skill-source.lock.json`).
- First public release since 4.7.2, so it also carries 4.7.3 and 4.7.4: no `hooks/`, no `tests/e2e/` or API-key commands in the README, and the Claude and API-key plugins moved to their own repositories (`thegram-one/thegram-plugin`, `thegram-one/thegram-plugin-api`).
- No change to the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata. The server side of this fix is in thegram-one/thegram-vault #397.

## 4.7.4 — 2026-11-07

- Split the plugin into three repositories, one per host: Claude stays in `thegram-one/thegram-plugin`, this repository carries Codex and ChatGPT, and `thegram-one/thegram-plugin-api` carries the API-key plugin. The Claude directory refused 4.7.3 for the packaging scripts and tests at the repository root (`LOCAL_CODE_FILE_TYPE`), so the Claude repository now holds only the Claude plugin files.
- Remove `.claude-plugin/`, `.mcp.json` and `release/claude-README.md` from this repository, and drop `build-claude` and the Claude compatibility checks from `scripts/package_plugin.py`. The portable ZIP now holds `plugin.json`, `mcp.json`, `skills/`, `assets/`, `LICENSE` and `NOTICE` only; the release publishes `thegram-cloud.zip` and no Claude ZIP.
- The Codex marketplace moves with the plugin: run `codex plugin marketplace remove thegram-cloud` and `codex plugin marketplace add thegram-one/thegram-plugin-codex`. The plugin identity, the MCP URL and the OAuth login do not change.
- No change to the bundled skill, the `thegram-cloud` identity, the MCP configuration or the listing metadata apart from the repository and support links.

## 4.7.3 — 2026-11-06

- Remove what the directory policy hold `MCP_FORWARDS_CREDENTIAL_ENV` ("Uses a credential from the user's machine", on 4.6.0 through 4.7.2) pointed at: `tests/e2e/` (the archived live harnesses read OAuth and bearer tokens from the environment and a local refresh-token store, and carried a local Chrome path and test mailbox) and the `THEGRAM_API_KEY` bearer-header commands in the README. API-key sign-in is documented at https://docs.thegram.one/guides/local-setup/; the plugin itself still signs in with OAuth only.
- Remove `hooks/hooks.json`. The directory will accept `command` hooks only from Verified organizations. The citation and completeness rules it echoed after each read stay in the bundled skill and the server instructions; only the per-read reminder is gone.
- No change to the bundled skill, the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.7.2 — 2026-11-05

- Fix the portable ZIP for the OpenAI plugin portal: it no longer contains `hooks/hooks.json`, and the packager now rejects any `hooks/` file in a public archive. The portal refuses plugins that contain hooks ("Plugins containing hooks cannot be submitted"), which blocked the 4.7.1 portable ZIP.
- Claude Code installs from this repository still load `hooks/hooks.json` (the citation and completeness reminder after each Thegram read). The Claude ZIP never carried hooks.
- No change to the bundled skill, the `thegram-cloud` identity, the MCP URL, OAuth configuration, assets or listing metadata.

## 4.7.1 — 2026-11-05

- Remove the forced recording rules from the bundled skill: it no longer requires the agent to offer "Save this to Thegram?" for decisions, tasks, commitments and outcomes the person states, to avoid silent saves, or to report what it left unsaved. Whether to suggest or make a save the person did not ask for is the agent's judgment.
- Keep the rest of recording unchanged: a request to record goes to the named Thegram vault, the agent writes what is known and names what is missing, follows the write procedure, and keeps the content in its answer when a write cannot land. Every read rule is unchanged.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged. The server instructions drop the same rules; no tool, scope or credential changes.

## 4.7.0 — 2026-11-04

- Replace the bundled skill with the 4.7.0 release from the shared skill source (6 KB, was 15.4 KB) for the five tools the server now lists: `vault_ask` (questions; `op` `hubs`, `browse`, `changes`, `comments`, `guide`), `vault_read`, `vault_add` (`op` `create`, `comment`, `restore`, `feedback`), `vault_change` (`op` `edit`, `move`, `delete`) and `vault_exact`. It states which surface it serves and defers to the server instructions on any other.
- Recording is the point: the agent records what the person asks to save, offers to record decisions, tasks, commitments and outcomes they state, never saves silently, and when a write cannot land keeps the content in its answer and says where it was not saved. Record types fall back to the closest type instead of a refusal.
- A request to record into a named vault or folder ("Thegram-dev docs") goes to that Thegram vault, never a local file; the skill description lists the record words (record, save, 기록, 저장, 남겨) so hosts load it for them. The agent reads the subject's own sources (a repository's README, design notes, manifest) and records what is known, naming what is missing instead of refusing.
- Reads decide the target first: the person's own work goes to `vault_ask` without scope; public or reference data goes through `vault_ask {op:"hubs", question}`, which ranks any number of hubs against the question (an unscoped answer also lists `scope.hub_candidates`). No hub is named in the skill. Hubs are never searched unscoped or mixed with own vaults, tags are copied from hits, `guide.gram`/`coverage.gram` explain a dataset, and a hit counts only when it matches every entity the question names.
- Filters go only in quoted `plan.conditions`; `terms` and `options` are for a find only. Counts come only from a complete `vault_exact`; an unresolved one is retried once in the catalog's alias words. A complete result is exact only within its scope, unknown upstream coverage is reported, and exact snapshots are read within their ~15-minute life. A read that cannot meet a rule still answers and names what is partial.
- Add a Claude Code hook (`hooks/hooks.json`) that follows every read answer with the citation and completeness rules. Other hosts rely on the skill and the server instructions.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged. Needs vaultd with the five-tool surface (thegram-one/thegram-vault#341) and the Gateway retrying `vault_add`/`vault_change` writes (thegram-one/thegram-mcp-gateway#5); rescan the MCP server on the plugin page.

## 4.6.0 — 2026-11-04

- License the plugin under Apache-2.0 (`LICENSE`) with a `NOTICE` that reserves the Thegram name and logo. Both files ship in the portable and Claude ZIPs, and `license` in `plugin.json` and `.claude-plugin/plugin.json` changes from `UNLICENSED` to `Apache-2.0`.
- Rewrite the listing around the current thegram.one concept, the AI knowledge base for enterprise AX: new descriptions, keywords, capabilities, default prompts and Korean translation. Add `documentationUrl` (https://docs.thegram.one) and point the portable manifest at `thegram-one/thegram-plugin`.
- Replace the bundled skill with the 4.6.0 release from the shared skill source. It covers the 14-tool surface including `vault_exact`, adds a table of the 22 record types (what each holds and which neighbouring type it is not) that drives the filter when reading and the type when writing, maps common questions to `type`, `status`, date and `vault_exact` calls, asks for `vault_guide` before the first write, and carries the coverage and validity cautions: candidates and groups never prove a count, and only a complete `vault_exact` execution does.
- Add the Codex marketplace `.agents/plugins/marketplace.json` (`codex plugin marketplace add thegram-one/thegram-plugin`, then `codex plugin add thegram-cloud@thegram-cloud`) and the README steps for installing on Codex and for replacing OAuth with an API key.

## 4.5.0 — 2026-10-31

- Replace the bundled skill with one short `SKILL.md` and drop the ten references. One method reads every vault and shared GramHub dataset: browse once for scope, search inside a folder, copy tags from a hit, narrow with `tag`, dates, `terms`, `group_by` and `order` (`-at` newest first, `at` oldest first), read the metadata of every answer, and open records before quoting them. The skill holds no recipe for a particular dataset; a dataset that does not fit the method is fixed in how it is stored.
- Record shapes, templates and write rules come from `vault_guide` and the tool schemas. The skill keeps only what a first write gets wrong: the record types, `x` values, id and link rules, the `request_id` and `sync.state` loop, the `edit-text` append for a new section, and the error table.
- Coding agents use the same plugin and endpoint with an API key bearer header (`claude mcp add --transport http … --header`, `codex mcp add … --bearer-token-env-var`, `opencode mcp add … --header`). The separate `thegram-memory` plugin is retired.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged; only versions, release notes and the skill change. Needs vaultd with `order` and title and tag ranking (thegram-one/thegram-vault#280) and the GramHub kind tags; rescan the MCP server on the plugin page.

## 4.4.3 — 2026-10-30

- Move the bundled skill, references and review cases from the 18 `gram_*` tools to the 13 `vault_*` tools the server now lists: `vault_guide`, `vault_search`, `vault_read`, `vault_browse`, `vault_changes`, `vault_comments`, `vault_create`, `vault_edit`, `vault_comment`, `vault_feedback`, `vault_move`, `vault_delete`, `vault_restore`.
- Reads keep their reach: `vault_search` takes the ranked recall's filters (`type`, `status`, `from`/`to`/`date`, `scope`, `mode`, `as_of`) and returns its `receipt`, `relevance` and `LOW_RELEVANCE` guidance, and `vault_search {receipt}` re-runs an earlier search; `vault_browse` lists vaults and folders, summarizes a document, lists records by `select {type, status, ...}` and a document's entity ids; `vault_read` reads records, sections (`§heading`, `§제3조`) and documents, at a past state with `as_of`, and follows a record's links with `relations`.
- A filtered search reads one folder of at most one cell of documents and a `select` five cells; a wider scope returns `E_SCOPE_TOO_WIDE` with the folders to choose from. `vault_guide` never fails on its own arguments.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged; only versions, release notes and the review cases' tool names change in the manifests. Needs the vaultd release that lists the `vault_*` tools (thegram-one/thegram-vault#246, #247 and #248); rescan the MCP server on the plugin page.

## 4.4.2 — 2026-10-27

- Import the validated public 4.4.2 skill for the 18-tool cloud surface: `gram_replay {receipt}` re-runs an earlier recall against the documents as they were, and `gram_recall` first pages carry a `receipt`.
- A recall first page that stops with `LOW_RELEVANCE` holds the strong matches; the skill follows `more` past it only when a question needs every match, and still follows and reports other incomplete coverage.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged; only versions and release notes change in the manifests.

## 4.4.1 — 2026-10-27

- Import the validated public 4.4.1 skill: task-driven research in bounded units, one deeply explained document per subject, typed claims with a verification basis (`basis:observed`, `basis:reported`, `basis:inferred`), version-pinned sources and `supports`/`contradicts` reasoning links, re-verification of claims whose sources changed, and a logic audit before completion.
- `SKILL.md` becomes a compact router with always-on rules; references are one step away. Synthetic test fixtures (`classification.json`, `lifecycle.json`) and `authoring-patterns.md` leave the shipped skill; `backfill.md` moves under `references/`.
- Keep `thegram-cloud`, the remote MCP URL, OAuth configuration, assets and listing metadata unchanged; only versions and release notes change in the manifests.

## 4.0.2 — 2026-10-24

- Import the validated public 4.0.2 workflow with self-contained records, natural-question retrieval checks and source-read revision/hash protection for section replacements.
- Pin the accepted release archive SHA256 and exact skill file hashes instead of the obsolete `thegram-memory` source path.
- Keep `thegram-cloud`, the remote MCP URL and OAuth configuration unchanged; remove document-chat delegation from current installation guidance.
- Retain the existing Claude listing metadata and marketplace while updating their versions for the directory rescan.

## 2.4.1 — 2026-10-23

- Import the canonical `thegram-memory` 3.5.1 search-first project-binding workflow; preserve the 2.4.0 document-chat read-mode behavior.
- Keep the OAuth configuration, MCP endpoint, plugin identity and other bundled workflows unchanged.

## 2.4.0 — 2026-10-23

- Import the canonical `thegram-memory` 3.5.0 read-mode workflow. Agents answer requests sent in read mode without operations; `E_READ_ONLY` means resubmit with the reply alone.
- Keep the OAuth configuration, MCP endpoint, plugin identity and other bundled workflows unchanged.

## 2.3.0 — 2026-10-19

- Import the canonical 3.4.0 skill: an agent keeps each piece of work as one task (`owner` its agent name, `s` the repository, `start`/`done`), moves `x` with the work (`waiting` with the question, `review` with what to look at, `blocked` with what stops it, `completed` with the outcome) and records each PR, merge, release, deployment or verification as one step event linked `part-of` that task, never one per commit or test run.
- The AI work board (thegram-ui 3.32) reads this shape. The OAuth configuration and MCP endpoint are unchanged.

## 2.2.0 — 2026-10-19

- Import the canonical 3.3.0 skill: scheduled automations write one run record per execution (failed sources as `failed:<source>` tags), keep each found item once with `ref`, `at`, `source:`/`topic:` tags and a `derives` link to the run that first found it, and tag watched things `target`; what needs a person follows the project's own rule, a change still ahead becomes a dated task and harm nobody can act on stays a risk.
- The research, monitoring and collected-log dashboards (thegram-ui 3.31.0, vaultd `1a6bf40`) read this shape. The OAuth configuration and MCP endpoint are unchanged.

## 2.1.2 — 2026-10-19

- Import the canonical 3.2.2 skill: every document follows Core's one record vocabulary (`gram@1`), so `gram_create` takes no template. One status table gives each status its open, done or closed class, which the dashboard, `gram_brief`, `gram_recall {status}` and the graph all count by; `mitigated` risks and `proposed` decisions stay open.
- Closing a record: rewrite `d` in the same patch, link resolving evidence `related` rather than `supports`, reconcile the same fact in other documents first, and keep `ref` to links others can open (no `file://` or local paths). A new classification case covers a fix that resolves one risk and only mitigates another.
- Needs the vaultd release that serves the one vocabulary; the OAuth configuration and MCP endpoint are unchanged.

## 2.1.1 — 2026-10-19

- Import the canonical 3.2.1 skill: classify atomic facts by meaning; reuse tracked tasks, components and metric identities; preserve proposed decisions, incomplete work, relation scope and source dates. No automatic commit events or invented historical task lifecycles.
- Add worked classification regressions and widget data contracts for status classes, goal links, calendars, metrics, saved-layout readiness and runtime-only capabilities.
- The eight shared skill files match the tested private ChatGPT plugin 2.1.1 after the canonical frontmatter identity replacement. Package and adapter configuration are unchanged.

## 2.1.0 — 2026-10-18

- Document chat: the skill (pinned from `thegram-mcp` 3.2.0, commit `bc0e2dd`) tells ChatGPT how to subscribe to the `chat.task.created` MCP event and answer each request with `chat_task_get`, `chat_doc_read` and one `chat_task_submit`, which read and change only the document the request came from. The contract reference lists the chat tools, event and errors.
- The listing adds the document chat capability, one positive and one negative review case, and 2.1.0 release notes. The MCP E2E accepts the four chat tools beside the `gram_*` tools.
- The OAuth configuration and MCP endpoint are unchanged. The tools and event need the vaultd release from thegram-one/thegram-vault#26; rescan the MCP server on the plugin page after it is deployed.

## 2.0.9 — 2026-10-16

- The Claude manifest declares the directory listing fields: display name Thegram, the Thegram logo as its icon, and the support, privacy policy and terms URLs. This clears the directory validator's missing privacy policy warning. No MCP, OAuth, skill, server, credential or production setting is changed.

## 2.0.8 — 2026-10-16

- The OpenAI listing's AI access section, in English and Korean, now says "compatible AI assistants and coding agents" instead of naming ChatGPT and Claude. No MCP, OAuth, skill, server, credential or production setting is changed.

## 2.0.7 — 2026-10-16

- Rewrite the OpenAI and Claude listing around "Where your thoughts connect": everyday life, learning, hobbies and teamwork, not only projects. Refresh the English and Korean descriptions, capabilities, example prompts, keywords and Claude manifest descriptions.
- Describe web document editing, document/dashboard/graph views on the web, widget dashboards, semantic search with word fallback, revision history and per-agent access. Drop the outdated claim that Graph is desktop-only.
- Add the Claude Code marketplace install line to the README. No MCP, OAuth, skill, server, credential or production setting is changed.

## 2.0.6 — 2026-10-16

- Return to the single portable package used through 2.0.4: root `plugin.json` with the OpenAI listing, icons, review cases and publication notes, plus `mcp.json`, `.claude-plugin/` and `.mcp.json`. The OpenAI directory reads its listing from it again; the Claude directory is submitted from the repository's `.claude-plugin/plugin.json` root.
- Remove the `.app.json` binding; directory ZIP uploads must not include apps.
- Keep the 2.0.5 shared workflow: `skills/thegram-cloud/` is the pinned import of `thegram-mcp`'s `skills/thegram-memory/`, and builds reject drift.
- Coding agents continue to use `thegram-mcp` with scoped API keys. No server, OAuth scope, credential or production setting is changed.

## 2.0.5 — 2026-10-16 (withdrawn)

- Split the release into `thegram-chatgpt-2.0.5.zip` and `thegram-claude-2.0.5.zip`. Neither is a valid OpenAI directory upload: without the root `plugin.json` the listing metadata and icons are missing, and the ChatGPT ZIP includes `.app.json`, which directory ZIP uploads do not accept. Do not submit either.
- Imported the `thegram-mcp` 3.1 skill and references as the one workflow source with pinned file hashes.

## 2.0.4 — 2026-10-16

- A record of the wrong kind, such as a commit written as a task, is treated as a mistake rather than history: the skill reports it and, with the user's consent, keeps the fact as an `event` and removes the wrong record. Changing records to move a number stays forbidden.
- Tools, MCP/OAuth configuration, package identity and review cases are unchanged from 2.0.3.

## 2.0.3 — 2026-10-16

- Dashboard: the skill now says what the Project Tracker counts. Progress, open tasks and the task board count `task` records (cancelled/superseded stay in the total); goal rings count tasks linked `part-of` the goal; risks count by status; a metric chart needs repeated `value`/`observed` updates on one metric; revision history is recording time. Planned work is a `task` closed with `completed` + `done`; a commit, release or deploy is an `event`. Adding, splitting, relabelling or completing records to move a number is forbidden; a misleading number is reported instead.
- Body: a mention `[label](@id)` sits inside a sentence; body collections render in the document view, not on the dashboard.
- Tools, MCP/OAuth configuration, package identity and review cases are unchanged from 2.0.2.

## 2.0.2 — 2026-10-16

- Recording: when saving is authorized, the skill maps each kind of outcome to one linked record (accepted or replaced decision, shipped or verified event, caveat as risk or task, status change with `old`, metric observation) and reads the root project record before the first write. Nothing qualifying means nothing is written.
- Folders: Thegram Cloud vaults support folders (`gram_folder`, `gram_move`, `gram_list {}`), so the skill reuses a document wherever it sits, moves or creates folders only when asked, and never creates a second document because an expected path is empty. Contracts no longer claim only root vault documents are writable.
- Writes: `gram_create` accepts `request_id` and replays an identical create; Cloud `gram_patch` rejects `action`/`action_target` (`E_ARGUMENT`), so template requirements are met with ordinary operations and `E_ACTION` guidance is removed. `gram_relations` takes `from: {path, entity}`.
- Tools, MCP/OAuth configuration, package identity and review cases are unchanged from 2.0.1.

## 2.0.1 — 2026-10-14

- Thegram 2.0.1 shows one dashboard per document type: `project@1` Project Tracker, `schedule@1` Journal, `knowledge@1` Knowledge. The bundled skill, contracts and README now say so: pick one template for a new document with `gram_create {template}`; only a declared document is editable on its dashboard; a document without a template shows Core's recommended dashboard (`~project@1`) read-only, and the agent declares a template only when the user asks; an unknown template declaration has no dashboard. Wording that suggested several screens or boards per template is removed.
- Tools, MCP/OAuth configuration, package identity and review cases are unchanged from 2.0.0.

## 2.0.0 — 2026-10-14

- Start new memories from a template: schedule@1 for schedules and journals, project@1 for tasks and projects, knowledge@1 for research, knowledge and operations notes. Create with `gram_create {template}` and follow `gram_profile {topic: "templates"}` for required fields, status values and action ids.
- Write to the head by default: omit base_revision and expected_hash, give each set/unset `old` (the value read, null if empty) and use `values` for repeated fields. Reread and decide on `E_PRECONDITION`; fix `E_TEMPLATE` and `E_ACTION` by `details.diagnostics` (field, expected, example) before dropping an action.
- Add live agent-scope MCP E2E with a fresh Logto client, one-time-token cookie sign-in, CSRF-protected grant management, default-only visibility, hidden ungranted vaults, read/write enforcement, and immediate revocation with the same unexpired MCP token/session. Clean temporary vaults/documents and the Logto application; write credential-redacted JSON request/response evidence.
- Keep the ordinary MCP E2E on the default granted Thegram vault unless a pre-granted mount is specified; creating an arbitrary vault no longer implies agent write access.
- Explain per-agent scopes and Connected agents settings in README, package descriptions, reviewer expectations and bundled skill error guidance. Preserve five positive and three negative review cases and existing package identity/version/OAuth bindings.
- Record the unavailable MCP document-delete coverage explicitly: no deletion tool exists, and app API tokens do not exercise agent grants. Report the next endpoint’s production MCP audience as an isolation risk.
- Document Claude custom-connector setup using the existing MCP endpoint and CIMD OAuth, separately from bundled-skill installation and directory publication.
- Preserve safety-hint checks in the live consent E2E without pinning the entire annotations object or initialization wording.

## 1.5.4 — 2026-10-13

- Thegram Cloud recall now ranks by meaning like the desktop app: `semantic` and `hybrid` work and `auto` fuses keyword and semantic ranks. Update the skill, contracts and README, which previously said cloud recall was keyword-only.
- Explain how to recognize a keyword fallback: `gram_capabilities.semantic` unavailable, or a recall reporting `mode`/`reason` such as `SEMANTIC_INDEX_STALE` while a new document is indexed. Historical (`as_of`) recall stays keyword-only.

The server-side change was deployed separately to vault.thegram.one; this package changes no MCP/OAuth configuration, credentials, access or scopes.

## 1.5.3 — 2026-10-12

- Clarify purpose-based .gram memory for people and AI: save only what the user asks to save, with source attribution and revision history; Cloud supports Document and Dashboard, with Graph in the desktop app. MCP/OAuth configuration is unchanged.
- Update the package's save-consent guidance and public installation documentation to require explicit user authorization. This package change does not establish the deployment state of server-side onboarding instructions.
- Prepare the synthetic Atlas review fixture; keep reviewer account details and portal configuration private.
- Record five positive and three negative live cases in ChatGPT web on 2026-10-12. The runs used a dev-mode custom `gram` MCP connection without the bundled skill and do not establish bundled-skill behavior. The recordings are published at https://thegram.one/review/openai/.
- The three recordings are publicly available: [review cases](https://thegram.one/assets/review/thegram-review-cases-en.mp4), [ChatGPT walkthrough](https://thegram.one/assets/review/chatgpt-gram-demo-en.mp4), and [web/Mac montage](https://thegram.one/assets/review/thegram-chatgpt-web-mac-montage-en.mp4).

Owner maintenance: if the service requests updated terms acceptance, complete it before continuing. Before each repeat run, restore Atlas to the clean fixture and remove `northstar-website-refresh` if present; the existing authorized user account can be reused.

No server deployment or credential/access/scope change is performed by this package update. The review recordings are publicly available at the URL above.

## 1.5.2 — 2026-10-12

- Reposition the public plugin for people and AI working from shared, purpose-based .gram memory, with source-grounded history and relationships kept in one reusable file.
- Clarify the same records' document/dashboard/graph presentation and revision history in compatible apps: Cloud supports Document and Dashboard; Graph is available in the desktop app. Preserve connector-provided context only when saving is authorized, without implying direct Slack/Gmail fetching or indiscriminate capture.
- Synchronize package manifests at 1.5.2 and align the English/Korean listing, marketplace and skill description. Preserve thegram-cloud identity, C.Lab developer, Roy Kim author and existing MCP/OAuth configuration.
- Keep five positive and three negative scenarios; attribute the staging outcome to the user's report rather than independently verified evidence.

These package changes do not deploy the cloud server, change accounts/access/scopes/OAuth/credentials, or establish review submission or publication.

## 1.5.1 — 2026-10-12

- Align the OpenAI interface developer name with C.Lab and synchronize public package manifests at version 1.5.1; keep Roy Kim as package author.
- Finalize the five-positive/three-negative English review cases and proposed recording sequence; add explicit ISO 8601 UTC historical `gram_changes` guidance to the reviewer materials and bundled skill/contracts.
- Record that 1.5.3 updates package consent guidance and reviewer setup, cases, and published recording status.

No cloud server deployment, account/access/scope change, OAuth change, or credential change accompanies these metadata and documentation updates.

## 1.5.0 — 2026-10-11

- Replace broad connector capture instructions with the English durable project-memory lifecycle for dot and other cloud agents: current context, selective retrieval, authorized outcomes, readable purpose/state/reasons/evolution and unresolved work.
- Add source-grounded typed-record/relationship guidance, stable metric IDs, honest event/recording time, conflict/replay recovery, supported-view limits and fictional lifecycle payloads.
- Bundle the single thegram-cloud skill and its references through the portable release package and the existing private ChatGPT ZIP update route.
- Preserve private plugin identity, app bindings, connection settings, unknown metadata and unrelated skills during ZIP updates; validate discovery and reject unsafe archives.
- Add offline package/behavior validation and exact-commit CI. Keep cloud/local integration, storage verification, host installation and renderer verification distinct.

No cloud server deployment, access/scope change or credential change accompanied 1.5.0.
