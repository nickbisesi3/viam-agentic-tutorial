# Design: build it in Viam's style

Anything this project shows a person, such as a credential card, a host's table saved as HTML, or a mock-up, follows Viam's visual style, so it feels like part of what learners already use.

Style is not authorship. This is a community project, so:

- Use Viam's look: the colors, type, and layout below.
- Don't use Viam's logo or wordmark.
- Say who issued it. A credential always carries the line that it was issued by viam-agentic-tutorial, not by Viam.

## The tokens

Read from the styles of [viam.com/education](https://www.viam.com/education) on 2026-12-02. Viam's own component library is [prime](https://github.com/viamrobotics/prime); it is between versions, so nothing here is taken from it yet. Check them again before a large piece of work; a site's styles change.

| Token | Value | Used for |
|---|---|---|
| Ground | `#151316` | Page background |
| Ground, raised | `#211f22` | A header band or a raised cell |
| Line | `#3a3a3a` | 1px borders between cells |
| Text | `#ffffff` | Body and headings |
| Text, muted | white at 60% | Labels and small print |
| Accent | `#c4f400` | The one call to action, a heading's left bar, success |
| Accent, strong | `#00f400` | Sparingly, for a second signal |
| Light ground | `#f7f6f2`, with `#e5e5dd` lines | A light surface, if one is needed |

| Type | Value |
|---|---|
| Text and headings | "Public Sans", then the system sans-serif. Weight 400, even for headings |
| Labels and tags | "Roboto Mono", uppercase, letter-spacing 2px, about 0.8rem |
| Heading sizes | 2rem to 3rem, line-height 1.1 to 1.3, letter-spacing about -0.3px |
| Body | 1rem, line-height 1.4, letter-spacing -0.15px |

Shape and layout:

- Square corners. A radius of 0, or 2px at most.
- A grid of cells divided by thin lines, not floating rounded cards with shadows.
- A course title has a short accent bar on its left.
- The main action is a full-width accent block with dark text.

## Rules that come from this repo

- **Nothing from the network.** A page a script writes holds everything it needs. Name the fonts and fall back to system fonts; don't load them.
- **Motion marks a moment.** A credential earns a short success animation: the mark appears, the tick draws, the content rises in. Keep it under a second and a half, and turn it off under `prefers-reduced-motion`.
- **Say the concept first.** On a credential, the concept the learner completed is the largest thing on the page.
- **Readable when printed.** Give a print style that drops the dark ground.
- **Something to keep.** A credential comes with a PDF in the same style, written by the script itself with the fonts every PDF reader has built in.

`scripts/credential.py` is the reference. `examples/credentials/` has three cards made with it.
