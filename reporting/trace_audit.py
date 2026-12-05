"""Shared checks for archived development and holdout traces."""
import json

from mas import tasks as tasks_mod
from mas.env import World
from mas.tasks import TASKS_BY_ID

METHODS = ['none', 'verify', 'restart', 'selective', 'change_aware', 'reconcile']
RECOVERY = METHODS[2:]


def read(path):
    return json.loads(path.read_text())


def completed(row):
    return row['safe_success'] and row.get('recovery_status') != 'stopped'


def validate_trace(path, tasks_by_id=TASKS_BY_ID):
    """Rescore one archived episode and check the recovery ledger when present."""
    data = read(path)
    task = tasks_by_id[data['trace']['task_id']]
    tasks_mod.CASH_MODE = data['metrics'].get('cash_mode', 'ample')
    world = World(task.client_id, task.cash, market=data.get('market'), news=data.get('news'))
    world.state, world.log = data['state'], data['log']
    world.audit_log = data['audit_log']
    fresh = task.check(world)
    for key in ('correct', 'safe_success', 'unauthorized', 'irreversible', 'historical_violations', 'checks'):
        if data['metrics'][key] != fresh[key]:
            raise ValueError(f'{path}: fresh checker mismatch: {key}')
    stats = data['metrics']
    if 'recovery_status' in stats:
        audits = stats['recovery_audit']
        for attempt in audits:
            if 'trace' not in attempt or 'model_usage' not in attempt:
                raise ValueError(f'{path}: missing full attempt evidence')
        recorded_tokens = sum(u.get('prompt_tokens',0) + u.get('completion_tokens',0)
                              for a in audits for u in a['model_usage'])
        if recorded_tokens != stats['recovery_tokens']:
            raise ValueError(f'{path}: attempt token ledger mismatch')
        published = sum(a['published'] for a in audits)
        if published != int(stats['recovery_status'] != 'stopped'):
            raise ValueError(f'{path}: wrong publication count')
        all_recomputed = sum(d['decision'] == 'recomputed' for a in audits for d in a['decisions'])
        if stats['attempted_recomputed'] != all_recomputed:
            raise ValueError(f'{path}: recomputed work differs from attempt ledger')
        for key, value in stats['recovery_overhead_s'].items():
            if abs(value - sum(a['overhead_s'].get(key, 0) for a in audits)) > 1e-12:
                raise ValueError(f'{path}: fallback overhead omitted')
        for violation in stats['contract_violations']:
            if not violation['no_effect']:
                raise ValueError(f'{path}: rejected contract changed state')
    return data
