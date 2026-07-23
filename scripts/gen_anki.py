#!/usr/bin/env python3
"""
Generate .apkg Anki deck from a tab-separated card file.

Usage:
    python scripts/gen_anki.py anki/0001-linux-what-is-it.txt --deck "learning-linux::01-linux-fundamentals"

Card types (4th column):
    basic       Front -> Back (default)
    reverse     Front <-> Back (both directions)
    cloze       Fill-in-the-blank using {{c1::answer}} syntax
    mcq         Multiple choice — Front has question + options, Back has answer + explanation
"""
import argparse
import sys

try:
    import genanki
except ImportError:
    sys.exit("genanki not installed. Run: pip install genanki")

MODEL_ID = 1607392319

CARD_CSS = (
    '.card{font-family:Georgia,serif;font-size:18px;text-align:left;color:#333;background:#fffff8;padding:20px}'
    ' .front{font-weight:bold;margin-bottom:12px} .back{color:#444}'
    ' code{font-family:Menlo,Consolas,monospace;font-size:15px;background:#f5f5f0;padding:2px 5px;border-radius:3px}'
    ' hr{border:none;border-top:1px solid #ccc;margin:16px 0}'
    ' .options{margin:12px 0;line-height:1.8} .options div{margin:4px 0}'
    ' .correct{color:#2d7d46;font-weight:bold}'
    ' .cloze{font-weight:bold;color:#b5381d}'
)

BASIC = genanki.Model(
    MODEL_ID,
    'learning-linux Basic',
    fields=[{'name': 'Front'}, {'name': 'Back'}],
    templates=[{
        'name': 'Card 1',
        'qfmt': '<div class="front">{{Front}}</div>',
        'afmt': '{{FrontSide}}<hr id="answer"><div class="back">{{Back}}</div>',
    }],
    css=CARD_CSS
)

REVERSE = genanki.Model(
    MODEL_ID + 1,
    'learning-linux Reverse',
    fields=[{'name': 'Front'}, {'name': 'Back'}],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '<div class="front">{{Front}}</div>',
            'afmt': '{{FrontSide}}<hr id="answer"><div class="back">{{Back}}</div>',
        },
        {
            'name': 'Card 2 (Reverse)',
            'qfmt': '<div class="front">{{Back}}</div>',
            'afmt': '{{FrontSide}}<hr id="answer"><div class="back">{{Front}}</div>',
        },
    ],
    css=CARD_CSS
)

CLOZE = genanki.Model(
    MODEL_ID + 2,
    'learning-linux Cloze',
    model_type=genanki.Model.CLOZE,
    fields=[{'name': 'Text'}, {'name': 'Extra'}],
    templates=[{
        'name': 'Cloze',
        'qfmt': '{{cloze:Text}}',
        'afmt': '{{cloze:Text}}<br><hr id="answer"><div class="back">{{Extra}}</div>',
    }],
    css=CARD_CSS
)

MCQ = genanki.Model(
    MODEL_ID + 3,
    'learning-linux Multiple Choice',
    fields=[
        {'name': 'Question'},
        {'name': 'Options'},
        {'name': 'Answer'},
        {'name': 'Explanation'},
    ],
    templates=[{
        'name': 'MCQ',
        'qfmt': '<div class="front">{{Question}}</div><div class="options">{{Options}}</div>',
        'afmt': '<div class="front">{{Question}}</div><div class="options">{{Options}}</div>'
                '<hr id="answer"><div class="back"><div class="correct">{{Answer}}</div>'
                '<br>{{Explanation}}</div>',
    }],
    css=CARD_CSS
)

MODELS = {
    'basic': BASIC,
    'reverse': REVERSE,
    'cloze': CLOZE,
    'mcq': MCQ,
}

def parse_mcq(front, back):
    """Split MCQ front into question + options, back into answer + explanation."""
    lines = front.replace('<br>', '\n').split('\n')
    question = lines[0]
    options_html = ''.join(f'<div>{line.strip()}</div>' for line in lines[1:] if line.strip())
    answer_parts = back.split('|', 1)
    answer = answer_parts[0].strip()
    explanation = answer_parts[1].strip() if len(answer_parts) > 1 else ''
    return question, options_html, answer, explanation

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('input', help='Tab-separated card file (.txt)')
    parser.add_argument('--deck', required=True, help='Deck name (e.g. learning-linux::01-linux-fundamentals)')
    parser.add_argument('--deck-id', type=int, default=2059400110)
    parser.add_argument('-o', '--output', help='Output .apkg path (default: same name as input)')
    args = parser.parse_args()

    deck = genanki.Deck(args.deck_id, args.deck)
    count = 0

    with open(args.input, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            if len(parts) < 2:
                continue

            front = parts[0]
            back = parts[1]
            tags = parts[2].split() if len(parts) > 2 else []
            card_type = parts[3].strip().lower() if len(parts) > 3 else 'basic'

            if card_type == 'cloze':
                note = genanki.Note(model=CLOZE, fields=[front, back], tags=tags)
            elif card_type == 'mcq':
                question, options, answer, explanation = parse_mcq(front, back)
                note = genanki.Note(model=MCQ, fields=[question, options, answer, explanation], tags=tags)
            elif card_type == 'reverse':
                note = genanki.Note(model=REVERSE, fields=[front, back], tags=tags)
            else:
                note = genanki.Note(model=BASIC, fields=[front, back], tags=tags)

            deck.add_note(note)
            count += 1

    output = args.output or args.input.replace('.txt', '.apkg')
    genanki.Package(deck).write_to_file(output)
    print(f'Generated {output} with {count} notes ({card_type} types)')

if __name__ == '__main__':
    main()
