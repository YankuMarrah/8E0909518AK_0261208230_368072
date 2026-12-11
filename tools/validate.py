"""Validate only the public definition artifacts; no firmware input required."""
from pathlib import Path
import hashlib,json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent.parent
manifest=json.loads((ROOT/'docs/manifest.json').read_text())
for name,digest in manifest.items():
    data=(ROOT/name).read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest, name+': hash mismatch'
    root=ET.fromstring(data)
    assert root.tag=='XDFFORMAT' and root.attrib['version']=='1.60'
    if name.startswith('definitions/'):
        objects=[e for e in root if e.tag in {'XDFTABLE','XDFCONSTANT','XDFFLAG','XDFPATCH','XDFCHECKSUM'}]
        ids=[e.attrib['uniqueid'].lower() for e in objects]
        assert len(ids)==len(set(ids))==1047
        assert sum(e.tag in {'XDFTABLE','XDFCONSTANT','XDFFLAG'} for e in objects)==1044
        assert not re.search(rb'/(?:Users|home)/[A-Za-z0-9_]',data), 'Private path'
for path in ROOT.rglob('*'):
    if '.git' in path.parts or not path.is_file():continue
    assert path.suffix.lower() not in {'.bin','.pdf','.zip','.html'}, 'Unexpected private/distribution artifact: '+path.name
    data=path.read_bytes()
    assert not re.search(rb'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----)',data), 'Possible credential'
print('PASS: published hashes, XDF XML/IDs/counts and excluded-artifact/credential checks')
