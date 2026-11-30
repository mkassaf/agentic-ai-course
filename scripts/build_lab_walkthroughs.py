#!/usr/bin/env python3
"""Build compact, large-type walkthroughs shared by labs 00–08 and the site."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WALKS = [
    ('Rules and replies', [('Input', 'Temperature: 30°C'), ('Two ways to answer', 'Python rule / model prompt'), ('Compare', 'Rule: water. Model: check reply.')], 'Try 20°C: the rule chooses tea.'),
    ('Give context, then check', [('Ask', 'Which API fits the mobile app?'), ('Carry the answer forward', 'Saved reply + “One drawback?”'), ('Check', 'Valid format? Sound decision?')], 'No previous reply → missing context.'),
    ('Search before answering', [('Question', 'Can Reporting read Orders data?'), ('Retrieve', 'Find two policies, including P1'), ('Answer with evidence', 'Use the owner’s API or events.')], 'Lunch question → insufficient evidence.'),
    ('One result feeds the next', [('First prompt', 'Suggest a vegetarian lunch.'), ('Save the reply', 'Example: vegetable pasta'), ('Second prompt', 'List three ingredients for it.')], 'Check: do the ingredients fit the dish?'),
    ('Three small tools', [('Look up', 'Get the Orders record.'), ('Validate', 'Name, owner, responsibility?'), ('Format', 'Turn the checked record into HTML.')], 'Missing field → report the error.'),
    ('Act, observe, repeat', [('Choose an action', 'Read Inventory metrics.'), ('Observe', 'The tool returns 70% failures.'), ('Choose the next action', 'Finish: circuit breaker.')], 'Need more facts? Act again. Max 5 turns.'),
    ('Park or museum?', [('Propose', 'Three reviewers, the same facts.'), ('Challenge and revise', '“Will we stay dry?”'), ('Vote', 'Two valid votes decide the place.')], 'Keep the different view in the record.'),
    ('Follow the answer', [('Decision', '“Visit the museum.”'), ('Proposal', '“Choose somewhere indoors.”'), ('Fact', '“It is raining today.”')], 'Trace ID = one run. Message ID = one item.'),
    ('Remember useful feedback', [('Review', '“Rainy walk? Take an umbrella.”'), ('Save with conditions', 'Rain = yes. Outdoors = yes.'), ('Recall only when it fits', 'Rainy walk: yes. Indoors: no.')], 'Unknown condition → no saved advice.'),
]


def main():
    out = ROOT / 'assets/images'
    for number, (title, nodes, note) in enumerate(WALKS):
        desc = '. '.join(f'{a}: {b}' for a, b in nodes) + '. ' + note
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="470" viewBox="0 0 520 470" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
                 '<rect width="520" height="470" rx="18" fill="#f3f5f7"/>',
                 '<g font-family="Arial, sans-serif" fill="#1a1a1a">',
                 f'<text x="260" y="42" text-anchor="middle" font-size="26" font-weight="bold">{escape(title)}</text>']
        for i, (label, example) in enumerate(nodes):
            y = 65 + i * 120
            parts.extend([f'<rect x="24" y="{y}" width="472" height="90" rx="12" fill="white" stroke="#adb8c2"/>',
                          f'<text x="44" y="{y+32}" font-size="24" font-weight="bold">{i+1}. {escape(label)}</text>',
                          f'<text x="44" y="{y+65}" font-size="23">{escape(example)}</text>'])
            if i < 2:
                parts.append(f'<path d="M260 {y+94}v18m-6-6 6 6 6-6" fill="none" stroke="#108a00" stroke-width="3"/>')
        parts.extend([f'<text x="260" y="440" text-anchor="middle" font-size="21">{escape(note)}</text>', '</g></svg>'])
        (out / f'lab-{number:02d}-walkthrough.svg').write_text('\n'.join(parts)+'\n')
    print(f'Built {len(WALKS)} lab walkthroughs')


if __name__ == '__main__':
    main()
