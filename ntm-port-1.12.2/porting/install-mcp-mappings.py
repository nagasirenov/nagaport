#!/usr/bin/env python3
"""Install the official stable_39 and optional 1.12.2 SRG ZIPs locally.

ForgeGradle 2.3 can fail to resolve these ZIP-only legacy artifacts when a
Maven mirror expects a POM. The local POMs only describe the original files.
"""
import argparse
import hashlib
from pathlib import Path
import zipfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('archive', type=Path, help='Official stable_39 archive')
parser.add_argument('--srg', type=Path, help='Official 1.12.2 SRG archive')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1] / '.local-dependencies/maven/de/oceanlabs/mcp'
files = {}


def stage(archive, name, version, filename, expected, required):
    data = archive.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f'Unexpected SHA-256 for {filename}.')
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None or not required <= set(z.namelist()):
            raise SystemExit(f'Invalid archive: {filename}.')
    dest = root / name / version
    files[dest / filename] = data
    files[dest / f'{name}-{version}.pom'] = f'''<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion><groupId>de.oceanlabs.mcp</groupId>
  <artifactId>{name}</artifactId><version>{version}</version><packaging>zip</packaging>
</project>
'''.encode('utf-8')


stage(args.archive, 'mcp_stable', '39-1.12', 'mcp_stable-39-1.12.zip',
      '13a31f28c11f8f395ffe7e8563ade459f5a0ee46493abbbde3ce6e9493ac4152',
      {'fields.csv', 'methods.csv', 'params.csv'})
if args.srg:
    stage(args.srg, 'mcp', '1.12.2', 'mcp-1.12.2-srg.zip',
          'bea27218818448851594889bf7d984df614ffc698bbe41599dd6237d627e3782',
          {'joined.srg', 'joined.exc', 'exceptor.json'})
for path, content in files.items():
    if path.exists() and path.read_bytes() != content:
        raise SystemExit(f'Existing dependency differs; refusing to overwrite: {path.name}')
for path, content in files.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open('xb') as f:
            f.write(content)
print('Installed verified MCP mapping archives in the local development repository.')
