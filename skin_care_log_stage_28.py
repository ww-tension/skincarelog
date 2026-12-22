# === Stage 28: Серии по дням ===
# Project: SkinCareLog
import collections


def compute_usage_runs(applications):
    """Group consecutive application days into runs.

    applications is an iterable of application records. Each record must
    carry a 'date' (comparable) and a 'tool' name. Consecutive days that
    share the same tool form a single run.
    """
    ordered = sorted(applications, key=lambda item: item['date'])
    runs = collections.deque()
    current = None
    for record in ordered:
        if current is None:
            current = _new_run(record)
        elif record['date'] == current['date'] + _one_day() and record['tool'] == current['tool']:
            current['days'].append(record['date'])
            current['tools'].append(record['tool'])
        else:
            runs.append(current)
            current = _new_run(record)
    if current is not None:
        runs.append(current)
    return runs


def _new_run(record):
    return {
        'tool': record['tool'],
        'days': [record['date']],
        'count': 1,
        'start': record['date'],
        'end': record['date'],
    }


def _one_day():
    return timedelta(days=1)
