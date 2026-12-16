"""Generate ordered plain-text tracks from numbered chapters. Python 3.9+."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
tracks = []
for src in sorted((root / 'manuscript').glob('[0-9][0-9][0-9].md')):
    doc = src.read_text(encoding='utf-8')
    lead, marker, essays = doc.partition('\n## ')
    if not marker or not lead.startswith('# '):
        raise ValueError(f'Missing chapter or essay heading in {src}')
    for n, section in enumerate(re.split(r'(?m)^\*\*\*$','## '+essays), 1):
        heading, _, prose = section.strip().partition('\n')
        body = prose.strip() + '\n'
        if not heading.startswith('## ') or not prose.strip() or re.search(
                r'(?m)^(?:#|---|\||>|- )|[*_\x60\[\]<>]|https?://', body):
            raise ValueError(f'Check formatting in {src}, essay {n}')
        key = f'{src.stem}-{n:02d}'
        path = f'narration/transcripts/{key}.txt'
        data = body.encode('utf-8')
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(data)
        tracks.append(dict(id=key, title=heading[3:], source=src.relative_to(root).as_posix(),
                           transcript=path, audio=f'audio/{key}.mp3',
                           sha256=hashlib.sha256(data).hexdigest(), words=len(body.split())))
if not tracks:
    raise ValueError('No manuscripts found')
(root / 'narration/manifest.json').write_bytes(
    (json.dumps({'tracks': tracks}, ensure_ascii=False, indent=2)+'\n').encode('utf-8'))
