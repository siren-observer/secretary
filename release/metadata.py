"""Bind publication to the exact source/build outputs; no customer data."""
import argparse
import hashlib
import json
from pathlib import Path
import re

p = argparse.ArgumentParser()
p.add_argument('--dist', type=Path, required=True)
p.add_argument('--source', required=True)
p.add_argument('--run', required=True)
a = p.parse_args()
if not re.fullmatch(r'[0-9a-f]{40}', a.source) or not a.run.isdigit():
    p.error('source and run identifiers must be exact')
digest = (a.dist / 'secretary.digest').read_text().strip()
if not re.fullmatch(r'sha256:[0-9a-f]{64}', digest):
    p.error('invalid OCI digest')
assets = sorted(a.dist.glob('secretary-linux-*.tar.gz'))
if len(assets) != 2 or not all(a.source in p.name for p in assets):
    p.error('publication must contain both exact-source native platforms')
metadata = {'apiVersion': 'siren.observer/publication/v1alpha1', 'component': 'secretary',
            'version': '0.4.0', 'repository': 'siren-observer/secretary', 'source': a.source,
            'workflow': '.github/workflows/publish.yml', 'runId': a.run,
            'image': 'ghcr.io/siren-observer/secretary@' + digest, 'rebuild': False,
            'nativeAssets': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in assets},
            'customerRuntimeAcceptance': 'not-inferred'}
(a.dist / 'publication.json').write_text(json.dumps(metadata, sort_keys=True, indent=2) + '\n')
assets.append(a.dist / 'publication.json')
(a.dist / 'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in assets))
