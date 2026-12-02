# Records: what groups learned, kept

This folder is where a host keeps the learning notes a group chose to share, so one group can be compared with the next.

It is empty until a host adds a group. `examples/records/` shows what the files look like.

## What's in a file

`records/<group>/<nickname>.json` is the data block from one learner's latest learning note: a nickname, the group, a date, the repo version and tutor setup, the concepts they claimed, counts of outcomes, predictions, and help, and their own short answers on what surprised them, where they got stuck and what they want to build next.

It never holds a real name, a key, a machine name, or an ID. `scripts/learning_note.py` refuses to write a note that looks like it holds one, and `scripts/learning_dashboard.py` checks every value again before saving.

## How a file gets here

1. A learner's tutor drafts a note at a milestone. The learner reads it and chooses whether to post it on their group's thread.
2. The host's agent reads the thread and runs `python3 scripts/learning_dashboard.py <thread> --save-records records/`.
3. The host commits the files. This repository is public, so that makes them public and permanent. The host decides, having told the group beforehand.

## Reading them

```sh
python3 scripts/learning_dashboard.py records/ --title "All groups" --out .host/all-groups.html
```

The dashboard's **Over time, by group** table has one row per group, oldest first.

Everything here is claimed by learners' own tutor agents, not verified. To remove a record, delete its file.
