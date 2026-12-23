# Thegram Cloud for Codex and ChatGPT

Thegram is the AI knowledge base for enterprise AX: it turns scattered documents and decisions into linked goals, decisions, requirements, evidence and sources that people, ChatGPT and Codex read as one record. Every answer can end with the documents it rests on, and every change is kept as history. This plugin pairs the Thegram remote MCP connector with one skill: ask Codex or ChatGPT to find an earlier decision, list the open risks of a project, count records exactly, or remember what you tell it to keep.

Version 5.20.0 keeps the existing connection settings. The skill, copied from the Thegram MCP server, makes a save lighter: before the first document or records write it reads one short guide, `@guide/write`, in the same call as the document; a write's receipt is what was stored, so it reads back only what a warning names; it reads `WORK.md` only to take up or close a task. The server lists six tools; `vault_curate` only puts back a change set of the server's own link repairs; a record that rests on one that changed says so where it is read. Asked to register your own to-do or appointment, the assistant now files it with one `vault_add` note call (`type` task or event) as a task you own or an event at its time, which your Thegram home and schedule show; the skill no longer says such things need an Inbox capability. The optional skill routes requests to the connected server and points to `WORK.md`, the loop an agent follows for tasks and project documents: pull an open task (or turn what a person asks, in conversation or in a comment written to it, into one), take it by setting `status` `active`, which holds it for two hours and longer while the agent works, do it, close it by setting `status` `completed` in one edit (evidence, a handoff and a comment are optional), and write work that repeats as a skill; `## Architecture` and `## Handoff` are edited in place, never appended to. Only a task has a status. A question about an uploaded file is answered from its content, by the file's name. `@guide/types`, `@guide/body` and `@guide/edit` hold the detail behind `@guide/write`. Earlier four-tool servers work without these references. No additional access or sign-in is required for an existing connection.

## One plugin per host

Thegram publishes three plugin repositories. Each carries only what its host loads.

| Host | Repository | Sign-in |
| --- | --- | --- |
| Claude: claude.ai, Claude desktop, Claude Code, the Claude directory | https://github.com/thegram-one/thegram-plugin | OAuth |
| Codex and ChatGPT (this repository) | https://github.com/thegram-one/thegram-plugin-codex | OAuth |
| Gemini (custom app) | https://github.com/thegram-one/thegram-plugin-gemini | OAuth |
| Coding agents and services that use a scoped API key: Claude Code, Codex, OpenCode, OMP, backends | https://github.com/thegram-one/thegram-plugin-api | API key |

Before 4.7.4 one repository (`thegram-one/thegram-plugin`) held all three. The Claude directory scans a repository root and refuses packaging scripts and tests, so the Claude plugin now stays alone in that repository and this one holds the Codex and ChatGPT package together with the packaging tools and tests.

## Install on Codex

This repository is a Codex marketplace (`.agents/plugins/marketplace.json`). In the Codex CLI:

```sh
codex plugin marketplace add thegram-one/thegram-plugin-codex
codex plugin add thegram-cloud@thegram-cloud
codex mcp login thegram
```

The plugin brings the skill (`thegram-cloud:thegram-cloud`) and the remote `thegram` MCP server; `codex mcp login thegram` signs in with your Thegram account through OAuth in the browser. Installing the plugin alone does not authorize access to your data. In the Codex app, add the same marketplace from the Plugins directory. Update with `codex plugin marketplace upgrade thegram-cloud`.

If you added this marketplace from `thegram-one/thegram-plugin` before 4.7.4, switch the source once; the plugin identity and the OAuth login stay the same:

```sh
codex plugin marketplace remove thegram-cloud
codex plugin marketplace add thegram-one/thegram-plugin-codex
```

To sign in with a scoped API key instead of OAuth, use the API plugin: https://github.com/thegram-one/thegram-plugin-api.

## Install in ChatGPT and other Agent Plugins hosts

The portable ZIP follows the Agent Plugins fixed-location layout: `plugin.json`, `mcp.json`, `skills/thegram-cloud/` (`SKILL.md` and `WORK.md`), `assets/`, `LICENSE` and `NOTICE`. Download the latest from https://thegram.one/download/latest/thegram-cloud.zip. A custom MCP connection supplies tools; it does not install the skill. An existing private, App-backed ChatGPT plugin keeps its App binding, interface and connection: overlay only the skill with `scripts/chatgpt-package.sh` (see below) and never replace it with the portable ZIP.

## Storage and access

Thegram vaults are visible only when allowed by the current connection. Use the exact refs the tools return; reuse the established document instead of inventing a path, copying between mounts or redirecting a failed save. Local-only folders are not visible to the cloud server.

A new agent starts with your shared permissions, which allow every vault you have, new ones included, until you narrow them. It never does more than your own role, your organization and the document's owner allow. Manage grants and disconnect agents in **Settings > Connected agents** at https://vault.thegram.one/settings/agents. A writable connection still requires user authorization before saving.

`AGENT_SCOPE_DENIED` is a tool error, not an empty result or a successful save. Stop the denied operation, explain the blocked scope and give the settings URL. Do not retry unchanged, switch credentials or destinations, or claim success. After an authorized scope change, rediscover mounts and use fresh revision/hash before an authorized retry.

## Data and permissions

Memory requests go to `https://vault.thegram.one/mcp`. Requests can contain structured queries and search words, selected document and record identifiers, and content and source references the user authorizes the assistant to save. The server returns the authorized vault data requested through that connection. OAuth sign-in follows the server's advertised authentication flow.

The plugin itself does not fetch Slack, Gmail or unrelated connected-app data. Reading another source does not authorize copying it into Thegram. Retrieval and drafts stay read-only. Writes stay within the approved purpose and destination. A save is reported with the ref and the sync state the server returned, and a queued write is not reported as saved. Search ranking is not guaranteed.

No local MCP command, lifecycle hook or automatic package installation is declared. The Python and shell tools in `scripts/` and `tests/` are developer tools for building and checking the package, not code that the plugin starts on a user's machine.

- Privacy: https://vault.thegram.one/legal/privacy
- Terms: https://vault.thegram.one/legal/terms
- Website: https://thegram.one
- Support: https://github.com/thegram-one/thegram-plugin-codex/issues

## Shared workflow provenance

The skill is written once, in the Thegram MCP server (`thegram-vault`, `rust/vaultd/crates/mcp/src/skills/thegram-cloud/SKILL.md`), which sends it to Claude; this repository and the API plugin carry the same files (`SKILL.md` and `WORK.md`) byte for byte, and the Claude plugin carries no copy. `skill-source.lock.json` records the thegram-vault commit the file was copied at, its SHA256 and the SHA256 of each file in the skill tree. `scripts/sync_skill.py --check` (run by CI) verifies the copy against the lock offline; `scripts/skill-copies.sh check` in thegram-vault compares it with the source on every skill change and nightly.

To take a later version of the skill, from a thegram-vault checkout with the change committed:

```sh
scripts/skill-copies.sh sync /path/to/thegram-plugin-codex /path/to/thegram-plugin-api
# or only this repository
python3 -B scripts/sync_skill.py --source /path/to/thegram-vault
```

The importer refuses an uncommitted source, replaces only its owned skill tree and updates the lock. Do not edit the generated skill independently. Set the release version in `plugin.json`, preserve the marketplace's local source route, and keep the remote MCP configuration and registered name unchanged.

## Build and verification

```sh
python3 -B scripts/sync_skill.py --check
python3 -B scripts/package_plugin.py build --output /tmp/thegram-cloud.zip
python3 -B scripts/package_plugin.py validate /tmp/thegram-cloud.zip
python3 -B -m unittest tests.test_packaging
```

To overlay the skill onto a private ChatGPT plugin download while keeping its identity, bindings and settings: `scripts/chatgpt-package.sh <downloaded plugin.zip> <version> [out.zip]`.

Complete all changes and builds before one final integrated E2E. Do not run individual unit, per-feature or partial scenarios during release work. A failed run requires a fix, completed builds and a rerun of the complete final E2E.

Keep test accounts, credentials, private reviewer details and local machine state out of public files.

## Releases and latest downloads

Pushing a `v<version>` tag that matches `plugin.json` runs `.github/workflows/release.yml`. It builds the portable ZIP, attaches it under a stable name (`thegram-cloud.zip`) together with a versioned copy and `SHA256SUMS`, and marks the release as latest. Links never name a version:

- Portable/ChatGPT/agents: https://github.com/thegram-one/thegram-plugin-codex/releases/latest/download/thegram-cloud.zip
- thegram.one alias: `https://thegram.one/download/latest/thegram-cloud.zip`

To release, bump `plugin.json` and the CHANGELOG, merge, then `git tag v<version> <merge-commit> && git push origin v<version>`.

## Review materials

The English [reviewer guide](review/reviewer-guide.md) defines five positive and three negative memory scenarios. The [demo script](review/demo-script.md) distinguishes the recordings from future bundled-package runs. Published recordings at https://thegram.one/review/openai/ used a dev-mode custom MCP connection; they do not prove that the 4.8.2 bundled skill ran in ChatGPT or Codex. Reviewer credentials belong only in the provider's private review channel, never in this repository or recordings.

Follow [CHANGELOG.md](CHANGELOG.md). Publishing a package does not deploy the server or change OAuth scopes or credentials.

License: [Apache-2.0](LICENSE) for this plugin's manifests, skill and packaging scripts; [NOTICE](NOTICE) reserves the Thegram name and logo, and the Thegram service and apps are provided under their own [terms](https://vault.thegram.one/legal/terms). Both files ship in every package.
