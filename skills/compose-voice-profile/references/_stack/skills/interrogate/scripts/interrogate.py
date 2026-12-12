from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

SKILL = Path(__file__).resolve().parents[1]
ITEM = re.compile(r'^### (i\d{3,}) \{#\1\}\s*$', re.M)
KINDS = {'observation', 'source_argument', 'context', 'method', 'limitation', 'interpretation', 'quotation'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n'


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode('utf-8')).hexdigest()


def file_hash(path):
    return digest(Path(path).read_bytes())


def metadata():
    path = SKILL / 'SKILL.md.tmpl'
    if not path.exists():
        path = SKILL / 'instructions.md'
    content = path.read_text(encoding='utf-8')
    version = re.search(r'^version: ["\']?([^"\'\n]+)', content, re.M)
    require(version is not None, 'Interrogate instruction version is unavailable')
    return {'name': 'interrogate', 'version': version[1], 'instruction_sha256': digest(content)}


def active_questions(path):
    data = load(path)
    require(data.get('schema_version') == 1 and isinstance(data.get('questions'), list), 'Question file needs schema_version 1 and questions[]')
    result = {}
    for row in data['questions']:
        require(isinstance(row, dict) and text(row.get('question_id')) and text(row.get('text')), 'Questions need IDs and text')
        require(row['question_id'] not in result, 'Question IDs must be unique')
        result[row['question_id']] = row
    result = {key: row for key, row in result.items() if row.get('status') not in {'deferred', 'out_of_scope'}}
    require(result, 'At least one active research question is required')
    return result


def item_bodies(markdown):
    result = {}
    for match in ITEM.finditer(markdown):
        require(match[1] not in result, 'Duplicate dossier item anchor')
        tail = markdown[match.end():]
        end = re.search(r'^#{1,3} |\Z', tail, re.M)
        result[match[1]] = tail[:end.start()].strip()
    return result


def check_content(directory, questions_path):
    directory = Path(directory).resolve()
    questions_path = Path(questions_path).resolve()
    questions = active_questions(questions_path)
    record = load(directory / 'record.json')
    markdown = (directory / 'dossier.md').read_text(encoding='utf-8')
    require(record.get('schema_version') == 1 and record.get('status') in {'complete', 'limited', 'blocked'}, 'Complete or explicitly limit the dossier index')
    for key in ['source_id', 'title', 'source_url', 'retrieved_at', 'version_label']:
        require(text(record.get(key)), f'Complete dossier {key}')
    require('INTERROGATE_PENDING' not in markdown and 'SOURCE_NEEDED' not in markdown, 'Dossier still contains unfinished placeholders')
    for heading in ['## Source and inspection', '## Relevant evidence', '## Question coverage', '## Critical appraisal and limits', '## Follow-up questions']:
        require(heading in markdown, f'Missing dossier section: {heading}')
    require(record['source_id'] in markdown and record['title'] in markdown and record['source_url'] in markdown, 'Dossier must identify its actual source')
    require(record.get('inspection') in {'full_text', 'excerpt', 'abstract', 'metadata'}, 'Record actual inspection basis')
    require(isinstance(record.get('inspected_ranges'), list) and record['inspected_ranges'] and all(text(v) for v in record['inspected_ranges']), 'Record actual inspected ranges or unavailable content')
    material = record.get('material')
    if record['inspection'] != 'metadata':
        require(isinstance(material, dict) and text(material.get('path')) and text(material.get('sha256')), 'Inspected content requires a preserved material capture')
    material_hash = None
    if material is not None:
        require(isinstance(material, dict) and text(material.get('path')), 'Invalid material capture')
        capture = Path(material['path'])
        if not capture.is_absolute():
            capture = directory / capture
        require(capture.is_file() and capture.stat().st_size > 0, 'Inspected material capture is missing or empty')
        material_hash = file_hash(capture)
        require(material_hash == material.get('sha256'), 'Inspected material changed; re-interrogate this version')
    bodies = item_bodies(markdown)
    require(isinstance(record.get('items'), list), 'Dossier items must be an array')
    require(list(bodies) == [row.get('item_id') for row in record['items']], 'Dossier anchors and index items must match exactly in order')
    require(record['inspection'] != 'metadata' or not bodies, 'Metadata-only access cannot support extracted findings')
    require(record['status'] != 'blocked' or record['inspection'] == 'metadata', 'Blocked access must not imply content inspection')
    items = {}
    for item in record['items']:
        iid = item['item_id']
        require(item.get('kind') in KINDS and item.get('basis') in {'direct', 'indirect'}, f'Record evidence kind and attribution basis: {iid}')
        require(text(item.get('locator')) and text(item.get('attribution')), f'Item needs original locator and attribution: {iid}')
        qids = item.get('question_ids')
        require(isinstance(qids, list) and qids and len(set(qids)) == len(qids) and set(qids) <= questions.keys(), f'Item has unknown or duplicate question IDs: {iid}')
        require(text(bodies[iid]) and item['locator'] in bodies[iid] and record['source_id'] in bodies[iid], f'Item body needs evidence text and internal source/locator citation: {iid}')
        items[iid] = {**item, 'body': bodies[iid], 'body_sha256': digest(bodies[iid])}
    coverage = record.get('coverage')
    require(isinstance(coverage, list) and len(coverage) == len(questions), 'Account for every active question')
    covered = set()
    for row in coverage:
        qid = row.get('question_id')
        require(qid in questions and qid not in covered and text(row.get('reason')), 'Coverage needs unique known question IDs and actual reasons')
        covered.add(qid)
        require(row.get('status') in {'addressed', 'partial', 'not_addressed', 'not_relevant', 'unavailable'}, 'Invalid question coverage status')
        ids = row.get('item_ids')
        require(isinstance(ids, list) and len(ids) == len(set(ids)) and set(ids) <= items.keys(), 'Coverage links unknown or duplicate evidence items')
        require(all(qid in items[iid]['question_ids'] for iid in ids), 'Coverage item does not address the assigned question')
        require(bool(ids) == (row['status'] in {'addressed', 'partial'}), 'Only addressed/partial coverage links retained evidence')
    coverage_map = {row['question_id']: row for row in coverage}
    require(all(iid in coverage_map[qid]['item_ids'] for iid, item in items.items() for qid in item['question_ids']),
            'Every retained item/question link must appear in coverage')
    appraisal = record.get('appraisal')
    require(isinstance(appraisal, dict) and all(text(appraisal.get(key)) for key in ['purpose', 'basis', 'scope', 'interests', 'independence']), 'Complete critical appraisal with its actual basis')
    for value in [appraisal.get('reliable_for'), appraisal.get('limitations'), record.get('follow_up_questions'), record.get('corrections')]:
        require(isinstance(value, list) and all(text(v) for v in value), 'Appraisal and follow-up lists must contain concrete text')
    return record, items, {'dossier_sha256': digest(markdown), 'record_sha256': file_hash(directory / 'record.json'),
                           'questions_sha256': file_hash(questions_path), 'material_sha256': material_hash,
                           'items': {iid: item['body_sha256'] for iid, item in items.items()}}


def validate_dossier(directory, questions_path):
    record, items, expected = check_content(directory, questions_path)
    receipt = load(Path(directory) / 'receipt.json')
    require(receipt.get('schema_version') == 1 and receipt.get('status') == 'sealed' and all(receipt.get(k) == v for k, v in expected.items()), 'Dossier receipt is missing or stale; recheck and seal the current inputs')
    require(receipt.get('skill', {}).get('name') == 'interrogate' and text(receipt['skill'].get('version')) and re.fullmatch(r'[0-9a-f]{64}', receipt['skill'].get('instruction_sha256', '')), 'Dossier receipt needs actual Interrogate version provenance')
    return record, items, receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description='Offline source dossier scaffolding and traceability checks. No retrieval or model calls.')
    parser.add_argument('command', choices=['init', 'seal', 'validate'])
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--questions', type=Path, required=True)
    parser.add_argument('--source-id')
    parser.add_argument('--title')
    parser.add_argument('--source-url')
    parser.add_argument('--material', type=Path)
    parser.add_argument('--replace', action='store_true')
    args = parser.parse_args(argv)
    try:
        directory = args.directory.resolve()
        if args.command == 'init':
            require(not directory.exists(), 'Dossier directory already exists; preserve earlier revisions')
            require(all(text(v) for v in [args.source_id, args.title, args.source_url]), 'Initialization needs source ID, verified title and actual source URL/path')
            active_questions(args.questions)
            record = load(SKILL / 'templates/record.json')
            record.update(source_id=args.source_id, title=args.title, source_url=args.source_url)
            if args.material:
                require(args.material.is_file(), 'Inspected material does not exist')
                record['material'] = {'path': str(args.material.resolve()), 'sha256': file_hash(args.material)}
            directory.mkdir(parents=True)
            (directory / 'record.json').write_text(dump(record), encoding='utf-8')
            (directory / 'dossier.md').write_text((SKILL / 'templates/dossier.md').read_text(encoding='utf-8'), encoding='utf-8')
            result = {'status': 'pending', 'directory': str(directory)}
        elif args.command == 'seal':
            receipt_path = directory / 'receipt.json'
            require(not receipt_path.exists() or args.replace, 'Receipt exists; preserve consumed revisions or use deliberate --replace')
            _, _, hashes = check_content(directory, args.questions)
            result = {'schema_version': 1, 'status': 'sealed', **hashes, 'skill': metadata()}
            receipt_path.write_text(dump(result), encoding='utf-8')
        else:
            record, items, _ = validate_dossier(directory, args.questions)
            result = {'status': 'consistent', 'source_id': record['source_id'], 'item_count': len(items)}
        print(json.dumps({'schema_version': 1, 'command': args.command, **result}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({'schema_version': 1, 'status': 'error', 'error': str(error)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    sys.exit(main())
