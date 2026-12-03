# Credentials: one per concept

A credential says a learner can use one Viam concept, and what the evidence was.

There is one credential per concept unit in the toolbox. `concepts/README.md` is the index of the units, by layer. `concepts.json` in this folder is the same list for the scripts. Both are built from the unit files by `python3 scripts/build_toolbox.py`. Don't edit either by hand: change the unit, then run the script.

This is a community project. A credential here is issued by viam-agentic-tutorial, not by Viam, and every card says so. Cards follow Viam's visual style (`docs/DESIGN.md`) and carry no Viam logo or wordmark.

Nothing here has been run with a real learner yet. Treat it as a first design.

## Earned in the learner's own project

Nobody walks the toolbox in order. A learner brings a project, each feature of it pulls in the concepts it needs (`guide/features.md`), and a credential can be earned for any concept the project has used. Two learners with different projects end up with different sets, and each can see what they've covered.

## The rule

A credential is never awarded on the tutor's say-so, and never on a right answer in the moment alone. The record (`docs/EVALUATION.md`) has to hold all of these before the `credential` event:

1. **Used.** A `concept_met` for the concept: a feature of the learner's project used it, and they saw the result.
2. **Explained, and checkable.** An `outcome` for the concept with the result `shown` or `explained`, and a `check`: how the learner said they'd check it worked, in their own words.
3. **Later evidence.** Something after that outcome, named in the credential's `basis`:
   - `recall`: a question about it, answered without help, at least fifteen minutes after the outcome.
   - `transfer`: the same idea used on a changed problem, with at most one hint.
   - `told`: the learner explained it to another person, a peer or the host. The learner reports this and the tutor didn't hear it.
4. **From Viam, where the unit lists facts.** The unit's **Viam can show:** lines become the concept's `evidence.viam` list. The tutor re-reads each one from the learner's machine at the moment of award, shows the learner what it read, and records them in the credential's `facts`. A concept with an empty list has nothing that can be read back, and the learner's evidence stands alone. The card says which kind it is.
5. **The decision, where the unit has one.** If the unit has a **Decision:** line, the concept came with a design decision (`guide/design-decisions.md`), and the record needs a `decision` event with that id before the credential. The learner can talk through the logic: the requirement that drove it and what would change it. There is no right answer. Two people can hold the same credential having decided opposite ways.

`python3 scripts/learner_report.py --check` fails a credential the record doesn't back, and one that names a concept the toolbox doesn't have.

Fifteen minutes is a first guess. Lab check S3 in `docs/LAB-CHECKS.md` is there to test it against what an observer sees.

## Awarding reads, and never writes

The tools the tutor may use to re-read a concept's facts are these, and only these: `list_organizations`, `list_organization_locations`, `list_machines`, `read_part_status`, `read_simulation`, `read_machine_config`, `list_datasets`.

Awarding a credential never writes to Viam, never reads logs, and never connects to a live machine. A unit's **Viam can show:** line must be a fact one of these tools can return.

## What a generated entry holds

Each entry in `concepts.json` comes from one unit. `docs/METHODOLOGY.md` has the unit's fields.

| Field | Meaning | Built from the unit's |
|---|---|---|
| `id` | A short name, used in the learner record | **Id:** |
| `title` | The concept, in Viam's wording | heading |
| `layer` | The number of its layer in the toolbox, 1 to 12 | file |
| `unit` | The layer file the unit is in | file |
| `status` | `run`, `written`, or `named` | **Status:** |
| `you_can` | One sentence, starting "You can". It goes on the card | **End state:** |
| `evidence.learner` | What the learner shows. The same for every concept: the rule above | |
| `evidence.viam` | Facts read back from Viam with the read-only tools. May be empty | **Viam can show:** |
| `needs` | Ids of the units this one builds on | **Needs:** |
| `go_deeper` | Where Viam teaches it: a list of `title` and `url` | links in **Viam teaches it:** |
| `sources` | Where the unit's facts came from | links in **Source:** |
| `decision` | The design decision it comes with. Optional | **Decision:** |
| `principle` | The principle to make visible while showing it. Optional | **Principle:** |

The file also holds `layers` (each layer's number, name and file), `read_only_tools` (the list above), and the `issuer` line.

A card links to Viam's material and doesn't copy it. `guide/viam-courses.md` has Viam's courses for learners.

## Briefing is recorded, and isn't a credential

An earlier design had a credential for directing an agent: briefs that carry their own check, and judging the evidence that comes back. It's gone. The toolbox is the parts list, and every credential is for a part.

Briefing is still the skill the whole project is built around, and it's still recorded: every `brief` event says whether it carried its own check, the report shows how many did, and the teaching audit flags a finished feature with no brief or no check.

## Levels

There is one level today: `claimed`. It means the learner's own tutor agent checked the evidence. Nobody else has verified it, and the file is easy to edit.
A credential that a host has verified is on hold. `docs/CREDENTIALS.md` has the earlier design notes. Nothing in them is built.

## The card

`python3 scripts/credential.py` makes a card for each credential in a record: an HTML file and a PDF of the same card. It shows the concept's title, its "You can" line, what the learner showed and how they'd check it, the basis, the facts read from Viam, the layer, and the go-deeper links. `examples/credentials/` has three, from a made-up record.

## Adding or changing a concept

Write or change the unit in its layer file (`docs/METHODOLOGY.md` has the contract), then run `python3 scripts/build_toolbox.py`. `python3 scripts/check_concepts.py` checks the units, and that this folder's `concepts.json` and the index are current.
