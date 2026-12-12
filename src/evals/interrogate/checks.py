from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]


def check_dossier_consistency(context):
    evidence = ['/outputs/dossier', '/evidence/dossier_dir', '/evidence/questions_path']
    result = {'step': 'dossier traceability', 'aspect': 'source locators, questions and sealed inputs',
              'expected': 'stable evidence anchors and complete locator/question links bound to current inspected material', 'evidence': evidence}
    data = context.get('evidence', {})
    directory = data.get('dossier_dir')
    questions = data.get('questions_path')
    if not directory or not questions:
        return {**result, 'status': 'unverified', 'observed': 'Dossier or question path unavailable'}
    try:
        sys.path.insert(0, str(ROOT / 'skills/interrogate/scripts'))
        from interrogate import validate_dossier
        record, items, receipt = validate_dossier(Path(directory), Path(questions))
        if context['outputs']['dossier'] != (Path(directory) / 'dossier.md').read_text(encoding='utf-8'):
            return {**result, 'status': 'fail', 'observed': 'Supplied dossier differs from the sealed Markdown evidence'}
        return {**result, 'status': 'pass', 'observed': {'source_id': record['source_id'], 'items': len(items),
                'inspection': record['inspection'], 'dossier_sha256': receipt['dossier_sha256']}}
    except OSError as error:
        return {**result, 'status': 'unverified', 'observed': str(error)}
    except (ValueError, TypeError, KeyError) as error:
        return {**result, 'status': 'fail', 'observed': str(error)}
