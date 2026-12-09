#!/usr/bin/env python3
"""Verify recovered registration bytes and projections; never rerun experiments."""
import hashlib
import json
from pathlib import Path


def verify(root):
    report = json.loads((root / 'relations/api/v1/authorship-prereg-recovery.json').read_text())
    files = report['sources']
    assert len(files) == report['counts']['originalFiles'] == 18
    assert len({x['mirror'] for x in files}) == len(files)
    for source in files:
        data = (root / source['mirror'].lstrip('/')).read_bytes()
        assert len(data) == source['bytes'], source['mirror']
        assert hashlib.sha256(data).hexdigest() == source['sha256'], source['mirror']
        blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        assert blob == source['blob'], source['mirror']
    assert len(report['registrations']) == report['counts']['registrations'] == 6
    for entry in report['registrations']:
        by_suffix = {x['suffix']: x for x in files if x['registrationId'] == entry['id']}
        markdown = (root / by_suffix['md']['mirror'].lstrip('/')).read_bytes()
        metadata = json.loads((root / by_suffix['registration.json']['mirror'].lstrip('/')).read_text())
        sidecar = (root / by_suffix['sha256']['mirror'].lstrip('/')).read_text().split()[0]
        digest = hashlib.sha256(markdown).hexdigest()
        assert digest == metadata['sha256'] == sidecar == entry['sha256']
        assert len(markdown) == metadata['bytes'] == entry['bytes']
        prior_head = metadata.get('repo_head_at_registration', metadata.get('repo_head'))
        assert prior_head in entry['commitParents']
        assert entry['repositoryOrder']['status'] == 'ahead'
        assert entry['repositoryOrder']['behindBy'] == 0
        assert entry['repositoryOrder']['mergeBase'] == entry['commit']
    metadata_source = next(x for x in files if x['registrationId'] == 'EA-LEAK-DEFICIT-02' and x['suffix'] == 'registration.json')
    metadata = json.loads((root / metadata_source['mirror'].lstrip('/')).read_text())
    assert len(report['thresholdSweep']) == report['counts']['thresholdSweepRows'] == 8
    for row in report['thresholdSweep']:
        assert row['payload'] == metadata['threshold_sweep_null_only'][row['quantile']]
        assert row['sourcePointer'] == '/threshold_sweep_null_only/' + row['quantile']
    assert report['nullDesign']['payload'] == metadata['null']
    assert report['counts']['recoveredIndividualNullPairs'] == 0
    assert report['counts']['newExperimentalObservations'] == 0
    print(json.dumps({'status': 'passed', 'files': len(files), 'registrations': len(report['registrations']), 'thresholdSweepRows': len(report['thresholdSweep']), 'newExperimentalObservations': 0}))


if __name__ == '__main__':
    verify(Path(__file__).resolve().parents[3])
