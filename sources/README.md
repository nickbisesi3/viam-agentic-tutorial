# Sources: Viam's work this repo builds on

This repo is a teaching layer. The doing comes from Viam's own teams: the MCP server, the docs, the courses, the agentic kit, the simulators, and the modules. Two files here say what has been read:

- `sources.json` lists each piece of Viam's work, where it is used here, and the ones we know about and don't use yet.
- `viam-docs-pages.txt` lists every page in the navigation of docs.viam.com.

A concept unit may teach only what has a source. Its **Source:** line links to a docs page that is in `viam-docs-pages.txt`, or to something that has an entry in `sources.json`.

This is a community project. Listing a source doesn't mean Viam endorses this repo.

## What an entry in `sources.json` holds

| Field | Meaning |
|---|---|
| `id` | A short name |
| `title`, `owner`, `url` | What it is, which team made it, and where it lives |
| `kind` | `docs`, `repo`, `course`, `tutorial`, or `video` |
| `what` | One sentence on what it gives a learner |
| `read`, `version` | When we last read it, and the version or commit if it has one |
| `files` | Files outside `concepts/` that use it, such as a guide. Each one links to it |
| `mentions` | Other words a file uses for it, besides its link. Optional |
| `idea` | For a source no unit and no file uses yet: what could be built on it |

There is no list of the units that cite a source. The lint finds them by their links.

## The docs page list

`viam-docs-pages.txt` is a snapshot of every page in the navigation of docs.viam.com, read from `https://docs.viam.com/sitetree.json`. The date it was read is on its first line. Each line after the header is one page: its title, then its address, indented by how deep it sits in the navigation. A heading that only redirects to its first page says `(redirect)`.

The lint checks every docs link on a unit's **Source:** and **Viam teaches it:** lines against this list. A link to a page that isn't in it fails, which catches an address that was guessed or has moved.

To refresh it, run `python3 scripts/refresh_docs_pages.py`. By hand, the script does this:

1. Fetch `https://docs.viam.com/sitetree.json`.
2. Walk the tree it holds, and write one line for each node: the node's title, ` | `, and its path as a full address starting with `https://docs.viam.com`. Indent each level by two spaces.
3. Change the date on the first line.
4. Run `python3 scripts/check_concepts.py`. A unit that cites a page which has gone now fails, and that unit needs its source read again.

## Add your team's work

1. Add an entry to `sources.json`, with the date you read it. If nothing uses it yet, leave `files` empty and write an `idea`.
2. To use it, link to it from a unit's **Source:** or **Viam teaches it:** line, or from a guide. If a guide or another file outside `concepts/` links to it, add that file to the entry's `files`.
3. Run `python3 scripts/check_concepts.py`.

The lint keeps the map honest: a file listed under a source must link to it, a unit may cite only a source that is listed, and an entry that no unit and no file uses must say in `idea` what could.

## Not used yet

Some entries have an `idea` and nothing that uses them, among them the SDKs, the API, the visualization tools, the test widgets, the module starter and build action, the samples, the Micro-RDK, the motion tests, and the Homebrew formulae. Each `idea` says what a unit or a step could do with it. `docs/ROADMAP.md` has what's planned.
