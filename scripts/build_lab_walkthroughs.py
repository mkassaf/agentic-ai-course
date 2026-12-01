#!/usr/bin/env python3
"""Build compact, large-type walkthroughs shared by labs 00–17 and the site."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WALKS = [
    ('Rules and replies', [('Input', 'Temperature is 25°C.'), ('Two ways to answer', 'Run the rule and ask the model.'), ('Compare', 'Expect iced tea at the boundary.')], 'Check the drink and the reply format.'),
    ('Two messages, two jobs', [('User question', 'How many legs does a spider have?'), ('System says use a word', 'The model replies “eight”.'), ('System says use digits', 'The model replies “8”.')], 'Change the question to get a new fact.'),
    ('Search before answering', [('Question', 'How long can I keep a book?'), ('Retrieve', 'Find two notes, including L1.'), ('Answer with evidence', 'Keep the book for 21 days [L1].')], 'Weather question → insufficient evidence.'),
    ('One result feeds the next', [('Choose a dish', 'Suggest a vegetarian lunch.'), ('Check the ingredients', 'Pass along three checked ingredients.'), ('Write the recipe', 'Ask for three cooking steps.')], 'A rejected handoff stops the next call.'),
    ('Three small tools', [('Look up', 'Get the Pottery workshop record.'), ('Validate', 'Name, owner, and description?'), ('Format', 'Turn the checked record into HTML.')], 'A missing record returns an error.'),
    ('Act, observe, repeat', [('Read the trailhead', 'The sign points to the pond.'), ('Read the pond sign', 'The sign gives the code LILY.'), ('Report the code', 'Python checks the required lookups.')], 'Point the clue to the lookout to try again.'),
    ('Park or museum?', [('Propose', 'Three reviewers see the same facts.'), ('Challenge', 'Ask how the evidence supports a vote.'), ('Revise and count', 'Count valid proposals before and after.')], 'Keep the earlier reply and the challenge.'),
    ('Trace a locker choice', [('Outcome', 'The large locker fits.'), ('Proposal', 'The small locker is too narrow.'), ('Saved fact', 'The box is 35 cm wide.')], 'Change the box width and compare traces.'),
    ('Remember a local rule', [('Review', 'Groups use the rinse station.'), ('Save with conditions', 'Group session and washable paint.'), ('Recall for a later group', 'Sink changes to rinse station.')], 'A solo session still uses the sink.'),
    ('Compare two systems', [('Same cases', 'Support search and order lookup.'), ('Score each answer', 'Check labels and citation IDs.'), ('Compare the trade-off', 'Review calls and judge agreement.')], 'The answers and timings are synthetic.'),
    ('Choose a route', [('Read the case', 'A payment may already have succeeded.'), ('Select a route', 'Send uncertain cases for review.'), ('Count mistakes', 'Compare routes with human labels.')], 'A skipped review can be costly.'),
    ('Discover and call tools', [('Own the data', 'Orders exposes a lookup.'), ('Discover tools', 'Read each tool name and schema.'), ('Call and validate', 'Save a decision or reject bad input.')], 'Rejected calls leave the log unchanged.'),
    ('Load a skill', [('Read a catalog', 'See the available skill names.'), ('Select and load', 'Choose instructions for the task.'), ('Check the result', 'Validate the compensation order.')], 'Only the chosen instructions are loaded.'),
    ('Delegate a translation', [('Provider message', 'Receive a payment in provider format.'), ('Discover an agent', 'Find the payment adapter by its card.'), ('Send and translate', 'Return the internal payment format.')], 'Order reads the internal format.'),
    ('Connect a graph', [('Describe a change', 'Add an optional event field.'), ('Choose and check', 'Generate a contract and validate it.'), ('Retry if needed', 'Stop after two attempts.')], 'Existing consumers still need total.'),
    ('Frame the decision', [('Describe the brief', 'Checkout depends on several services.'), ('Build scenarios', 'Name a quality and a measure.'), ('Compare reviews', 'Count proposals and confidence.')], 'Check assumptions in every scenario.'),
    ('Learn from feedback', [('Split the cases', 'Keep feedback and test cases apart.'), ('Update trust', 'Score reviewers on feedback.'), ('Measure again', 'Compare votes on held-out cases.')], 'The test cases never update weights.'),
    ('Weight a decision', [('Compare options', 'Score a queue and an event log.'), ('Set priorities', 'Give each criterion a weight.'), ('Reweight', 'See how the ranking changes.')], 'The optional model scores evidence.'),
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
