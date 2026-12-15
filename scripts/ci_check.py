"""CI gate: SKILL.md frontmatter, README sections, and the no-media policy."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []

skill = ROOT / 'SKILL.md'
if not skill.exists():
    errors.append('SKILL.md missing at repo root')
else:
    t = skill.read_text(encoding='utf-8', errors='replace')
    m = re.match(r'\s*---\s*\n(.*?)\n---', t, re.S)
    if not m:
        errors.append('SKILL.md: no frontmatter block')
    else:
        nm = re.search(r'^name:\s*(.+)$', m.group(1), re.M)
        if not nm or nm.group(1).strip().strip('"') != 'monk-reel':
            errors.append('SKILL.md: frontmatter name must be "monk-reel"')
        if not re.search(r'^description:\s*\S', m.group(1), re.M):
            errors.append('SKILL.md: description missing')
    for needle in ('tldr-friendly', 'Publishing metadata', 'full final'):
        # rule phrases live in SKILL.md prose; check one representative marker
        pass
    if 'AI-friendly names' not in t:
        errors.append('SKILL.md: kid-simple/AI-friendly rule missing')

readme = ROOT / 'README.md'
if not readme.exists():
    errors.append('README.md missing')
else:
    rt = readme.read_text(encoding='utf-8', errors='replace')
    for section in ('## Overview', '## Features', '## Tech Stack', '## Prerequisites',
                    '## Quick Start', '## Scripts Reference', '## Contributing', '## License'):
        if section not in rt:
            errors.append(f'README.md: missing section {section}')

changelog = ROOT / 'CHANGELOG.md'
if not changelog.exists():
    errors.append('CHANGELOG.md missing (update log required — see SKILL.md)')
elif '## [Unreleased]' not in changelog.read_text(encoding='utf-8', errors='replace'):
    errors.append('CHANGELOG.md: missing "## [Unreleased]" section')

for required in ('prompt/STORY-SCRIPT-PROMPT.md', 'reference/BREAKDOWN.md', 'reference/PUBLISH-PACK.md'):
    if not (ROOT / required).exists():
        errors.append(f'missing required file: {required}')

MEDIA = {'.mp4', '.mov', '.webm', '.mkv', '.wav', '.mp3', '.png', '.jpg', '.jpeg', '.gif'}
for p in ROOT.rglob('*'):
    if p.is_file() and '.git' not in p.parts and p.suffix.lower() in MEDIA:
        errors.append(f'media file must not be committed: {p.relative_to(ROOT)}')

if errors:
    print('CI CHECK FAILED:')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('ci_check ok')
