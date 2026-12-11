# MiniAGI Skills

A community catalog of reusable procedures for
[MiniAGI](https://github.com/xdevlinuxuser/MiniAGI).

The official repository is `xdevlinuxuser/MiniAGI-Skills`. Any fork that keeps a
valid `index.json` on its default branch is discovered automatically and shown as
**thirdparty** in MiniAGI's list. Skills from this repository are shown as
**official**.

## Install a skill

```bash
miniagi skills list --online        # official + thirdparty catalog
miniagi skills download rust-release-tag
miniagi skills download linux-incident-triage
```

Downloads always use the network. You do not need to clone this repository.

```bash
miniagi skills list --offline       # skills already installed locally
miniagi skills show rust-release-tag
```

`skills list` without a flag is the local list, for backwards compatibility.
Use `--online` for the catalog and `--offline` to be explicit about local-only.

To replace a locally edited skill, add `--force`; the old `SKILL.md` is archived
under `versions/`. To use a different catalog, pass
`--source owner/name` to the list or download command.

## What is included

| Area | Skills |
| --- | --- |
| Rust | project bootstrap, release tags, test triage, dependency audit, workspace layout |
| Linux | host profile, incident triage, disk recovery, systemd, networking, package upgrades |
| Backup | home backup and verification, restore, PostgreSQL, SQLite |
| Git and GitHub | repository hygiene, merge conflicts, issue triage, PR review, release notes |
| Data and APIs | CSV cleanup, JSON API debugging, HTTP checks, log forensics |
| Operations | Docker Compose, systemd timers, incident postmortems |
| AI and meta | local models, skill authoring, custom tools, iterative debugging |
| Desktop | safe desktop automation |

## Repository layout

```
index.json                    catalog consumed by MiniAGI
skills/<slug>/SKILL.md        one procedure per directory
scripts/build_index.py        validates frontmatter and rebuilds index.json
.github/workflows/validate.yml
```

`SKILL.md` starts with frontmatter:

```markdown
---
name: Rust Release Tag
description: Cut a versioned Rust release and verify the published assets.
version: 1
author: xdevlinuxuser
tags: rust, git, release
---

# Rust Release Tag
...
```

## Add a skill

1. Create `skills/<slug>/SKILL.md` with a lowercase slug.
2. Fill in every frontmatter field.
3. Write when to use it, prerequisites, ordered steps, verification, and failure modes.
4. Run `python3 scripts/build_index.py` and commit both `SKILL.md` and `index.json`.
5. Open a pull request. The validate workflow runs
   `python3 scripts/build_index.py --check`.

Fork it if you want your own catalog. Your fork does not need a central
registration: MiniAGI reads the GitHub forks API and loads each fork's
`index.json`. Keep the default branch valid and your skills appear in the
catalog automatically.

Duplicate skill names are allowed across repositories. The official copy is
preferred for a plain `miniagi skills download <name>`. To install a specific
fork's version, pass `--source owner/fork`.

## Safety

A skill is Markdown instructions, not executable code. MiniAGI downloads the
declared files into `SKILLS/<slug>/` and records provenance in `.source.json`;
it does not run anything during installation. Skills can still tell an agent to
run commands, so review unfamiliar skills before using them.

## License

MIT. See [LICENSE](LICENSE).
