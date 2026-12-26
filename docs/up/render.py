"""Build the checkout-local BMUml viewer from the editable scenario pages."""

from html import escape
import json
from pathlib import Path
import re
from string import Template

import bmuml


ROOT = Path(__file__).resolve().parent
BLOCK = re.compile(r'^```json bmuml\n(.*?)^```$', re.MULTILINE | re.DOTALL)


def read_model():
    pages = [ROOT / 'use-cases.md', ROOT / 'architecture.md', *sorted(ROOT.glob('UC-*.md'))]
    diagrams, goals = [], {}
    for page in pages:
        text = page.read_text(encoding='utf-8')
        for block in BLOCK.findall(text):
            diagrams.append({'source': page.name, 'view': json.loads(block)})
        if page.stem.startswith('UC-'):
            lines = text.splitlines()
            goals[page.stem] = {
                'title': lines[0].removeprefix('# '),
                'flows': [line.split(' — ', 1)[1].replace('`', '') for line in lines
                          if line.startswith(('**Main flow**', '**Alternative**'))],
            }
    return {'diagrams': diagrams, 'goals': goals}


def build():
    template = Template((ROOT / 'viewer.html').read_text(encoding='utf-8'))
    # Keep the model inert, even when a label contains HTML or a closing script tag.
    data = json.dumps(read_model(), ensure_ascii=False).replace('<', r'\u003c')
    content = template.substitute(
        model=data, stylesheet=escape(bmuml.STYLESHEET.as_uri()),
        scripts='\n'.join(f'<script src="{escape(p.as_uri())}"></script>' for p in bmuml.SCRIPTS))
    output = ROOT.parent / '_build' / 'llamasrv.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(content, encoding='utf-8')
    return output


if __name__ == '__main__':
    print(build().as_uri())
