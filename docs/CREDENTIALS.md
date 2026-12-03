# Credentials that can be checked: a design

This is a design, not a feature, and it is on hold. Nothing on this page is built or deployed, and nothing will be until the maintainer says so. It was written before the tutorial was rebuilt around a project, features and concepts. The options below haven't been revisited since.

## What exists today

There is one credential per concept unit in the toolbox (`concepts/README.md`). A learner's own tutor agent awards one when the record holds the evidence (`credentials/README.md`): the learner used the concept in their project, explained it and said how they'd check it worked, showed it again later, and talked through the design decision it came with, if it has one. Where the unit lists facts, the tutor re-reads them from Viam. `scripts/credential.py` writes a card to the learner's computer.

That gives the moment of reward and an honest record. It has two limits:

- **A card can be faked.** It's a local HTML file. Anyone can edit it, and the agent that checked the evidence works for the learner. Every card says "claimed" for that reason.
- **A host has no shared view.** Host mode (`skills/host-a-group`) reads the room from Viam into a table on the host's own computer. Nobody else can open it, and it doesn't show credentials, only machine facts.

The two things this design is for: a credential link that can't be faked, and a dashboard a host can open and share.

## What any answer has to keep

- Reading Viam stays read-only: the seven tools in `credentials/README.md`, or a key with the same reach.
- No real names, keys, machine addresses, or IDs in a credential. A nickname only.
- A credential follows Viam's visual style (`docs/DESIGN.md`) but never claims Viam issued it: no Viam logo or wordmark, and it always says who issued it, unless Viam issues it.
- A learner chooses what leaves their computer, each time.
- If it fails on the day, learners still get their claimed cards.

## Option 1: host-issued, signed by the host

A host with read access re-verifies a claim from Viam and signs the credential with a key only they hold. A static page checks the signature.

How it would work:

1. The learner shows the host their claimed card, or sends the one `credential` line from their record.
2. The host's agent, in host mode, re-reads that concept's facts from the learner's machine with read-only tools. For a concept with no facts to read, the host has to see it done.
3. A script on the host's computer signs a small JSON object: nickname, concept, date, group label, the facts read, the level (`verified by host` or `witnessed by host`), and the host's label.
4. The credential becomes a link: the address of a static verify page, then `#`, then the signed object. The part after `#` is never sent to a server. The page checks the signature in the browser against the host's public key and shows the card, or says the signature doesn't match.

| | |
|---|---|
| Needs | A key pair on the host's computer; a signing script; one static page that holds the public key; somewhere to serve that page, or the page opened as a local file |
| Data that leaves the learner's computer | One credential line, given to the host by the learner. Nothing goes to a server: the signed object travels inside the link |
| Who runs it | The host, on their own computer, on the day |
| If it fails on the day | Learners keep claimed cards. Signing can be done afterwards from the same records, as long as the machines still exist |
| Can it be faked? | Not without the host's private key. A valid link can be copied, so it proves "this host signed this for this nickname", not who is holding it |
| Dashboard | None of its own. The host mode table stays local. The host could sign and publish a group summary the same way |

Open points to settle before building:

- **Signing with the standard library only.** Python's standard library can't make public-key signatures. The script would call a tool already on most computers (`openssl` or `ssh-keygen`) and the page would verify with the browser's built-in Web Crypto. The exact algorithm has to be one that both the host's tool and current browsers support; that needs testing on the hosts' actual computers before the day.
- **Where the verify page lives.** A static page on the project's own site is simplest, and needs the repository to be public. Serving it publishes no learner data, but it is still a hosted page, so it needs the maintainer's yes.
- **The host is the bottleneck.** One person verifying thirty learners is slow. Batch it: sign everything whose facts are met in one pass over the room.
- **No revocation.** A signed credential can't be taken back. Dating it and naming the group limits the harm.

## Option 2: a small hosted service

A service holds a read-only Viam key for the organization, verifies claims itself, and serves credential pages and a dashboard.

| | |
|---|---|
| Needs | A server, a database, a read-only organization key stored on it, sign-in for hosts, and someone on call |
| Data that leaves the learner's computer | Nickname, concepts, dates, and whatever the service reads from the organization: every machine's name and config in that location |
| Who runs it | The maintainer of this project, as a third party to Viam and to the organization's owner |
| If it fails on the day | No verified credentials and no dashboard until it's back. Claimed cards still work |
| Can it be faked? | No, as long as the service is trusted and the key stays safe |
| Dashboard | Yes, live and shareable |

What it costs beyond the server: an organization owner has to hand a community project a key that can read their whole organization, and that key then sits on someone else's machine. Learner data sits there too, which brings a privacy policy, deletion requests and, with learners under 18, consent. A one-person community project would be holding other people's data and credentials for an event it doesn't own.

## Option 3: the same, hosted by Viam

Viam runs the verification and the pages, inside the platform it already operates.

| | |
|---|---|
| Needs | Viam to decide to build it. From this project: the toolbox and the evidence rule, offered as a starting point |
| Data that leaves the learner's computer | Nothing new: the machine facts are already in Viam. Only the learner's own evidence would be added, if Viam wanted it |
| Who runs it | Viam |
| If it fails on the day | Same as option 2, with Viam's support behind it |
| Can it be faked? | No |
| Dashboard | Yes, and it could sit beside the organization the host already uses |

This is the only option where a credential could honestly carry Viam's name, and the only one with no third party holding a key. It is also the only one this project can't build. Its timeline is Viam's.

## Recommendation

Build **option 1** when the maintainer says go, and **propose option 3** to Viam Education using what a few sessions of option 1 show.

- Option 1 adds no server, no stored learner data and no key that reads someone's organization. The trust it asks for is the trust already in the room: a host the learners can see.
- It degrades to exactly what exists today, so a bad day costs nothing.
- It matches how the room works. A host signing a credential after reading the facts is what a teacher does when they check your work.
- Its records are the evidence for option 3: which concepts hold up, which facts really can be read back, and whether learners value the card.

Don't build option 2. It makes this project the custodian of an organization key and of learner data, to produce something Viam could host with neither problem.

For the first group session, use what exists: claimed cards for learners, and host mode for the room.

## Not decided here

- Which signing algorithm and tool, until tested on real host computers and browsers.
- Whether a signed credential should also name the tutor setup (agent, model, repo version).
- Whether Viam wants its course names on a community credential at all. Today a card links to Viam's material and says plainly that Viam didn't issue it.
