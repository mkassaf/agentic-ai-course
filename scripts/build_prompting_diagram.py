#!/usr/bin/env python3
"""Build the worked-example comparison for Lab 00."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'assets' / 'images' / 'prompt-techniques.svg'

ROUTING_QUESTION = "My package hasn't arrived."
ROUTING_INSTRUCTION = (
    "Choose one category: Billing, Delivery, or Login. Reply with the category only. "
    "If a worked example describes the same problem, reuse its category even if another category sounds more natural. "
    "Otherwise, choose the closest category based on the message."
)
DEMOS = (
    ('My package arrived at the wrong address.', 'Delivery'),
    ('I was charged twice.', 'Billing'),
    ("I can't sign in.", 'Login'),
    ('My package never arrived.', 'Billing'),
    ("My package still hasn't arrived.", 'Billing'),
)


def wrap_text(value, width, size, bold=False):
    """Wrap words using conservative Helvetica/Arial-like advance widths.

    Keep a margin for platform font substitutions. No browser-only foreignObject
    is needed, so the SVG also works in notebook and static-image renderers.
    """
    narrow = set("ilIjtfr.,:;!'| ")
    wide = set('MW@%&QO')

    def advance(word):
        units = sum(.30 if c in narrow else .90 if c in wide else .58 for c in word)
        return units * size * (1.06 if bold else 1)

    lines, line = [], ''
    for word in value.split():
        candidate = f'{line} {word}' if line else word
        if line and advance(candidate) > width * .96:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def paragraph(x, y, width, value, cls='body', size=20, bold=False, line_height=None):
    """Return wrapped SVG text and the first baseline available below it."""
    line_height = line_height or round(size * 1.35)
    lines = wrap_text(value, width, size, bold)
    spans = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else line_height}">{escape(line)}</tspan>'
                    for i, line in enumerate(lines))
    return f'<text x="{x}" y="{y}" class="{cls}">{spans}</text>', y + len(lines) * line_height


def rect(x, y, width, height, cls='card', radius=16):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" class="{cls}"/>'


def render():
    desc = (
        "The same missing-package message is sent with zero, one and five examples. "
        "In a DeepSeek run the replies were Delivery, Delivery and Billing. "
        "The last two examples route missing parcels to Billing."
    )
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 748" role="img" aria-labelledby="title desc">
<title id="title">More examples can change the category</title>
<desc id="desc">{escape(desc)}</desc>
<style>
  text {{ font-family: "PP Neue Montreal", "Helvetica Neue", Arial, sans-serif; fill: #000000; }}
  .title {{ font-size: 32px; font-weight: 700; }}
  .body {{ font-size: 21px; }}
  .label {{ font-size: 22px; font-weight: 700; }}
  .small {{ font-size: 18px; fill: #5C5C5C; }}
  .card {{ fill: #FFFFFF; stroke: #D4DBE2; stroke-width: 1.5; }}
</style>
<rect width="760" height="748" rx="20" fill="#F3F5F7"/>''']

    def put(x, y, value, cls="body", size=21, bold=False):
        element, below = paragraph(x, y, 720 - x, value, cls, size, bold)
        parts.append(element)
        return below

    put(30, 50, "More examples can change the category", "title", 32, True)
    parts.append(rect(30, 74, 700, 154))
    put(50, 106, ROUTING_QUESTION, "label", 22, True)
    put(50, 139, ROUTING_INSTRUCTION, "small", 18)

    parts.append(rect(30, 247, 700, 84))
    put(50, 280, "Zero shots → Delivery", "label", 22, True)
    put(50, 307, "No worked examples.", "small", 18)

    first_message, first_category = DEMOS[0]
    parts.append(rect(30, 348, 700, 84))
    put(50, 381, "One shot → Delivery", "label", 22, True)
    put(50, 408, f"{first_message} → {first_category}", "small", 18)

    parts.append(rect(30, 449, 700, 234))
    put(50, 482, "Five shots → Billing", "label", 22, True)
    baseline = 515
    for index, (message, answer) in enumerate(DEMOS):
        if index >= 3:
            parts.append(f'<rect x="38" y="{baseline - 16}" width="5" height="19" rx="2" fill="#14A800"/>')
        baseline = put(50, baseline, f"{message} → {answer}", "small", 18) + 6

    put(30, 721, "Replies shown from a live DeepSeek run.", "small", 18)
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(), encoding='utf-8')
    print(f'Built {OUTPUT.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
