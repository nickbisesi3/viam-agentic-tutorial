#!/usr/bin/env python3
"""Make a card for each credential in a learner record.

The tutor writes a `credential` event to .learner/log.jsonl when a learner
has met a concept's evidence (credentials/README.md). This script turns each
one into a single HTML file with no external assets, plus a PDF of the same
card to download, and prints a link to it.
It runs on the learner's own computer and sends nothing anywhere. Standard
library only.

    python3 scripts/credential.py                     # cards for .learner/log.jsonl
    python3 scripts/credential.py FILE --out-dir DIR  # another record, another folder
    python3 scripts/credential.py --nickname sam      # the name to show on the cards

A card is a claim, not proof: the learner's own tutor agent checked the
evidence, and the file is easy to edit. Every card says so.
"""
import argparse
import html
import pathlib
import re
import sys

import learner_report

ISSUER_LINE = ("Claimed. Checked by the learner's tutor agent. Not verified by a host. "
               "Issued by viam-agentic-tutorial, a community project, not by Viam.")

# The card follows Viam's visual style (docs/DESIGN.md): near-black ground,
# white Public Sans, uppercase mono labels, square corners and the lime
# accent. It carries no Viam logo or wordmark, and it always says who issued
# it. Fonts are named, not loaded: nothing comes from the network.
STYLE = """
:root { color-scheme: dark; --black: #151316; --black-2: #211f22; --grey: #3a3a3a;
  --white: #fff; --muted: rgba(255,255,255,.6); --lime: #c4f400; --green: #00f400;
  --sans: "Public Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "Roboto Mono", ui-monospace, Menlo, Consolas, monospace; }
* { box-sizing: border-box; }
body { margin: 0; padding: 2.5rem 1rem; background: var(--black); color: var(--white);
  font: 400 16px/1.4 var(--sans); letter-spacing: -.15px; }
main { max-width: 44rem; margin: 0 auto; border: 1px solid var(--grey); background: var(--black); }
.tag { margin: 0; color: var(--muted); font: 400 .8rem/1.3 var(--mono);
  letter-spacing: 2px; text-transform: uppercase; }
.hero { display: flex; gap: 1.5rem; align-items: center; padding: 2rem;
  border-bottom: 1px solid var(--grey); background: var(--black-2); }
.mark { position: relative; flex: none; width: 5.5rem; height: 5.5rem; }
.mark svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.plate { fill: var(--lime); transform-origin: 50% 50%; animation: pop .45s cubic-bezier(.2,1.4,.4,1) both; }
.tick { fill: none; stroke: var(--black); stroke-width: 7; stroke-linecap: square;
  stroke-dasharray: 60; stroke-dashoffset: 60; animation: draw .35s .35s ease-out forwards; }
.ring { fill: none; stroke: var(--lime); stroke-width: 2; transform-origin: 50% 50%;
  opacity: 0; animation: ring .9s .3s ease-out; }
.spark { stroke: var(--lime); stroke-width: 3; stroke-linecap: square; transform-origin: 50% 50%;
  stroke-dasharray: 10 60; stroke-dashoffset: 10; opacity: 0; animation: spark .7s .45s ease-out; }
.hero > div:nth-child(2) { flex: 1; }
.save { flex: none; padding: .75rem 1.25rem; background: var(--white); color: #000;
  font: 400 .8rem/1 var(--mono); letter-spacing: 1px; text-transform: uppercase; text-decoration: none; }
.save:hover, .save:focus-visible { background: var(--lime); outline: none; }
.done { margin: .35rem 0 0; font-size: 1.25rem; letter-spacing: -.25px; }
.done b { color: var(--lime); font-weight: 600; }
section { padding: 1.5rem 2rem; border-bottom: 1px solid var(--grey);
  animation: rise .5s ease-out both; }
section:nth-of-type(1) { animation-delay: .5s; } section:nth-of-type(2) { animation-delay: .6s; }
section:nth-of-type(3) { animation-delay: .7s; } section:nth-of-type(4) { animation-delay: .8s; }
h1 { margin: .6rem 0 1rem; padding-left: .9rem; border-left: 4px solid var(--lime);
  font: 400 2rem/1.2 var(--sans); letter-spacing: -.3px; text-wrap: balance; }
.can { margin: 0; font-size: 1.25rem; line-height: 1.4; letter-spacing: -.25px; }
p, ul { margin: .5rem 0 0; }
ul { padding-left: 1.1rem; }
li { margin: .3rem 0; }
li::marker { color: var(--lime); }
code { font: .875em var(--mono); color: var(--lime); overflow-wrap: anywhere; }
.pair { display: grid; grid-template-columns: 1fr 1fr; gap: 0; padding: 0; }
.pair > div { padding: 1.5rem 2rem; }
.pair > div + div { border-left: 1px solid var(--grey); }
.deeper a { display: block; margin-top: .75rem; padding: .8rem 1rem; background: var(--lime);
  color: var(--black); font-weight: 500; text-decoration: none; }
.deeper a:hover, .deeper a:focus-visible { background: var(--white); outline: none; }
.deeper small { display: block; margin-top: .4rem; color: var(--muted); font-size: .875rem; }
.claim { padding: 1.25rem 2rem; color: var(--muted); font-size: .875rem; }
@keyframes pop { from { transform: scale(0); } to { transform: scale(1); } }
@keyframes draw { to { stroke-dashoffset: 0; } }
@keyframes ring { 0% { opacity: .9; transform: scale(.7); } 100% { opacity: 0; transform: scale(1.7); } }
@keyframes spark { 0% { opacity: 1; stroke-dashoffset: 10; } 100% { opacity: 0; stroke-dashoffset: -34; } }
@keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@media (max-width: 34rem) { .hero { flex-direction: column; align-items: flex-start; }
  .pair { grid-template-columns: 1fr; } .pair > div + div { border-left: 0; border-top: 1px solid var(--grey); } }
@media (prefers-reduced-motion: reduce) { *, *::before { animation: none !important; }
  .tick { stroke-dashoffset: 0; } }
@media print { body { background: #fff; color: #000; } main, .hero { background: #fff; }
  .save { display: none; } .tag, .claim, .deeper small { color: #444; } code, .done b { color: #000; } * { animation: none !important; }
  .tick { stroke-dashoffset: 0; } }
"""

# The success mark: a lime plate, a tick that draws itself, a ring and eight sparks.
MARK = ('<div class="mark" role="img" aria-label="Completed"><svg viewBox="0 0 100 100" aria-hidden="true">'
        '<rect class="ring" x="8" y="8" width="84" height="84"/>'
        + "".join(f'<line class="spark" x1="50" y1="50" x2="50" y2="-6" transform="rotate({angle} 50 50)"/>'
                  for angle in range(0, 360, 45))
        + '<rect class="plate" x="8" y="8" width="84" height="84"/>'
        '<path class="tick" d="M30 52 L44 66 L71 36"/></svg></div>')


def rich(text, sentence=False):
    """Escape text for HTML, and show `backticked` words as code."""
    text = str(text)
    if sentence and text[:1].islower():
        text = text[0].upper() + text[1:]
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))


LATER = {"recall": "Later, they recalled it without help.",
         "transfer": "Later, they used it on a changed problem.",
         "told": "Later, they explained it to another person."}


def shown(event):
    """The learner's evidence, and the later evidence the credential rests on."""
    text = str(event.get("evidence", "")).strip()
    later = LATER.get(event.get("basis"))
    if not later:
        return text
    return f"{text}{'' if text.endswith('.') else '.'} {later}"


def card(nickname, event, concept, setup):
    can = concept["you_can"]
    can = can[len("You can "):] if can.startswith("You can ") else can
    facts = event.get("facts") or []
    if facts:
        read = "<ul>" + "".join(f"<li>{rich(fact, True)}</li>" for fact in facts) + "</ul>"
    else:
        read = "<p>Nothing about this concept can be read back from Viam. The learner's evidence stands alone.</p>"
    deeper = []
    for pointer in concept.get("go_deeper", []):
        lessons = "; ".join(html.escape(lesson) for lesson in pointer.get("lessons", []))
        link = f'<a href="{html.escape(pointer["url"], quote=True)}">{html.escape(pointer["title"])} &rarr;</a>'
        deeper.append(link + (f"<small>Lessons: {lessons}</small>" if lessons else ""))
    date = html.escape(str(event.get("t", ""))[:10]) or "no date"
    title = html.escape(concept["title"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: completed by {html.escape(nickname)}</title>
<style>{STYLE}</style>
</head>
<body>
<main>
<div class="hero">
{MARK}
<div>
<p class="tag">Concept completed</p>
<p class="done"><b>{html.escape(nickname)}</b> earned a credential</p>
</div>
<a class="save" href="{html.escape(concept["id"])}.pdf" download>Download PDF</a>
</div>
<section>
<p class="tag">The concept</p>
<h1>{title}</h1>
<p class="can">{html.escape(nickname)} can {rich(can)}</p>
</section>
<section>
<p class="tag">What they showed</p>
<p>{rich(shown(event), True)}</p>
</section>
<section>
<p class="tag">Read from Viam when it was claimed</p>
{read}
</section>
<section class="pair">
<div><p class="tag">Date</p><p>{date}</p></div>
<div><p class="tag">Level</p><p>Claimed{' · ' + html.escape(setup) if setup else ''}</p></div>
</section>
<section class="deeper">
<p class="tag">Go deeper with Viam's own material</p>
{"".join(deeper)}
</section>
<p class="claim">{html.escape(ISSUER_LINE)}</p>
</main>
</body>
</html>
"""


class Pdf:
    """A one-page PDF, written by hand so the script needs no library.

    It uses the fonts every PDF reader has built in (Helvetica and Courier),
    so nothing is embedded and nothing is fetched. Coordinates are in points
    from the top-left corner; the page is US Letter.
    """
    WIDTH, HEIGHT = 612, 792
    FONTS = {"sans": ("F1", 0.52), "bold": ("F2", 0.54), "mono": ("F3", 0.6)}  # name, width per point

    def __init__(self):
        self.ops, self.links = [], []

    @staticmethod
    def color(value):
        return " ".join(f"{int(value[i:i + 2], 16) / 255:.3f}" for i in (1, 3, 5))

    def rect(self, x, y, w, h, fill=None, stroke=None):
        if fill:
            self.ops.append(f"{self.color(fill)} rg {x:.1f} {self.HEIGHT - y - h:.1f} {w:.1f} {h:.1f} re f")
        if stroke:
            self.ops.append(f"{self.color(stroke)} RG 0.75 w {x:.1f} {self.HEIGHT - y - h:.1f} {w:.1f} {h:.1f} re S")

    def path(self, points, stroke, width):
        moves = " ".join(f"{x:.1f} {self.HEIGHT - y:.1f} {'m' if i == 0 else 'l'}" for i, (x, y) in enumerate(points))
        self.ops.append(f"{self.color(stroke)} RG {width} w 0 J {moves} S")

    def width(self, text, font, size):
        return len(text) * size * self.FONTS[font][1]

    def wrap(self, text, font, size, width):
        lines, line = [], ""
        for word in str(text).split():
            trial = f"{line} {word}".strip()
            if line and self.width(trial, font, size) > width:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + [line] if line else lines

    def text(self, x, y, text, font="sans", size=11, fill="#ffffff", spacing=0):
        safe = str(text).encode("cp1252", "replace").decode("latin-1")
        safe = safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        self.ops.append(f"BT /{self.FONTS[font][0]} {size} Tf {spacing} Tc {self.color(fill)} rg "
                        f"{x:.1f} {self.HEIGHT - y:.1f} Td ({safe}) Tj ET")

    def paragraph(self, x, y, text, font="sans", size=11, fill="#ffffff", width=440, leading=1.4):
        """Draw wrapped text with its first baseline at y; return the y below it."""
        for line in self.wrap(text, font, size, width):
            self.text(x, y, line, font, size, fill)
            y += size * leading
        return y

    def link(self, x, y, w, h, url):
        self.links.append((x, self.HEIGHT - y - h, x + w, self.HEIGHT - y, url))

    def save(self, path, title):
        def clean(value):
            return str(value).encode("cp1252", "replace").decode("latin-1").replace("\\", "").replace("(", "").replace(")", "")

        stream = "\n".join(self.ops).encode("latin-1")
        annots = " ".join(f"{8 + i} 0 R" for i in range(len(self.links)))
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.WIDTH} {self.HEIGHT}] /Contents 4 0 R "
             f"/Resources << /Font << /F1 5 0 R /F2 6 0 R /F3 7 0 R >> >> /Annots [{annots}] >>").encode(),
            b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>",
        ]
        for x1, y1, x2, y2, url in self.links:
            objects.append((f"<< /Type /Annot /Subtype /Link /Rect [{x1:.1f} {y1:.1f} {x2:.1f} {y2:.1f}] /Border [0 0 0] "
                            f"/A << /S /URI /URI ({clean(url)}) >> >>").encode("latin-1"))
        objects.append(f"<< /Title ({clean(title)}) /Creator (viam-agentic-tutorial) >>".encode("latin-1"))
        out, offsets = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"), []
        for number, body in enumerate(objects, 1):
            offsets.append(len(out))
            out += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
        start = len(out)
        out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
        out += "".join(f"{offset:010d} 00000 n \n" for offset in offsets).encode()
        out += (f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R /Info {len(objects)} 0 R >>\n"
                f"startxref\n{start}\n%%EOF\n").encode()
        pathlib.Path(path).write_bytes(bytes(out))


def pdf_card(path, nickname, event, concept, setup):
    """The same card as the HTML one, in the same style, as a one-page PDF."""
    black, raised, line, white, muted, lime = "#151316", "#211f22", "#3a3a3a", "#ffffff", "#a1a0a2", "#c4f400"
    plain = lambda text: str(text).replace("`", "")
    sentence = lambda text: plain(text)[:1].upper() + plain(text)[1:]
    can = concept["you_can"]
    can = can[len("You can "):] if can.startswith("You can ") else can
    left, right, inner = 56, 556, 80
    width = right - inner - 24
    pdf = Pdf()
    pdf.rect(0, 0, Pdf.WIDTH, Pdf.HEIGHT, fill=black)
    pdf.rect(left, 56, right - left, 96, fill=raised)
    pdf.rect(inner, 76, 56, 56, fill=lime)
    pdf.path([(inner + 14, 106), (inner + 24, 116), (inner + 43, 94)], black, 4.5)
    pdf.text(inner + 76, 98, "CONCEPT COMPLETED", "mono", 8.5, muted, 1.5)
    pdf.text(inner + 76, 120, nickname, "bold", 14, lime)
    pdf.text(inner + 76 + pdf.width(nickname, "bold", 14) + 5, 120, "earned a credential", "sans", 14, white)

    y = 152

    def rule(at):
        pdf.rect(left, at, right - left, 0.75, fill=line)

    def label(text, at):
        pdf.text(inner, at, text.upper(), "mono", 8.5, muted, 1.5)

    rule(y)
    label("The concept", y + 26)
    title_lines = pdf.wrap(concept["title"], "sans", 22, width - 14)
    pdf.rect(inner, y + 40, 3.5, 26 * len(title_lines), fill=lime)
    y = pdf.paragraph(inner + 14, y + 60, concept["title"], "sans", 22, white, width - 14, 1.18)
    y = pdf.paragraph(inner, y + 4, f"{nickname} can {plain(can)}", "sans", 13, white, width) + 8
    rule(y)
    label("What they showed", y + 26)
    y = pdf.paragraph(inner, y + 46, sentence(shown(event)), "sans", 11, white, width) + 8
    rule(y)
    label("Read from Viam when it was claimed", y + 26)
    y += 46
    facts = event.get("facts") or []
    for fact in facts:
        pdf.rect(inner, y - 6, 4, 4, fill=lime)
        y = pdf.paragraph(inner + 14, y, sentence(fact), "sans", 11, white, width - 14) + 3
    if not facts:
        y = pdf.paragraph(inner, y, "Nothing about this concept can be read back from Viam. "
                          "The learner's evidence stands alone.", "sans", 11, white, width)
    y += 8
    rule(y)
    label("Date", y + 26)
    pdf.text(inner, y + 46, str(event.get("t", ""))[:10] or "no date", "sans", 11, white)
    pdf.text(306, y + 26, "LEVEL", "mono", 8.5, muted, 1.5)
    below = pdf.paragraph(306, y + 46, "Claimed" + (f" - {setup}" if setup else ""), "sans", 11, white, right - 306 - 24)
    pdf.rect(290, y, 0.75, below - y + 8, fill=line)
    y = below + 8
    rule(y)
    label("Go deeper with Viam's own material", y + 26)
    y += 40
    for pointer in concept.get("go_deeper", []):
        pdf.rect(inner, y, right - inner - 24, 26, fill=lime)
        pdf.text(inner + 10, y + 17, f"{pointer['title']}  ->", "bold", 10.5, black)
        pdf.link(inner, y, right - inner - 24, 26, pointer["url"])
        y += 40
        lessons = "; ".join(pointer.get("lessons", []))
        if lessons:
            y = pdf.paragraph(inner, y, f"Lessons: {lessons}", "sans", 9.5, muted, width, 1.35)
        pdf.text(inner, y, pointer["url"], "mono", 8, muted)
        y += 18
    rule(y)
    y = pdf.paragraph(inner, y + 22, ISSUER_LINE, "sans", 9.5, muted, width, 1.35)
    pdf.rect(left, 56, right - left, y - 56 + 6, stroke=line)
    pdf.save(path, f"{concept['title']}: completed by {nickname}")


def main():
    parser = argparse.ArgumentParser(description="Make a card for each credential in a learner record.")
    parser.add_argument("file", nargs="?", default=".learner/log.jsonl")
    parser.add_argument("--out-dir", help="folder for the cards (default: credentials/ next to the record)")
    parser.add_argument("--nickname", help="the name to show; never a real name")
    args = parser.parse_args()

    record = pathlib.Path(args.file)
    if not record.exists():
        sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl during your first workflow.")
    events, problems = learner_report.load(record)
    if problems:
        print(f"FAIL {record}: fix the record before making cards", file=sys.stderr)
        for problem in problems:
            print(f"       - {problem}", file=sys.stderr)
        return 1
    concepts = learner_report.load_concepts()
    summary = learner_report.summarize(events)
    if not summary["credentials"]:
        print("No credentials in this record yet. The tutor awards one when a concept's evidence is met.")
        return 0

    starts = [event for event in events if event["event"] == "session_start"]
    recorded = next((event["nickname"] for event in reversed(events) if event.get("nickname")), None)
    nickname = args.nickname or recorded or ("a learner" if record.stem == "log" else record.stem)
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else record.parent / "credentials"
    out_dir.mkdir(parents=True, exist_ok=True)
    for event in summary["credentials"]:
        concept = concepts.get(event["concept"])
        if concept is None:
            print(f"skipped {event['concept']}: not in credentials/concepts.json", file=sys.stderr)
            continue
        path = out_dir / f"{concept['id']}.html"
        setup = "; ".join(summary["setups"])
        path.write_text(card(nickname, event, concept, setup))
        pdf_card(path.with_suffix(".pdf"), nickname, event, concept, setup)
        print(f"{concept['title']}: {path.resolve().as_uri()}")
        print(f"    PDF to keep or send: {path.with_suffix('.pdf').resolve().as_uri()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
