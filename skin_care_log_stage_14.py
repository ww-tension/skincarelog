# === Stage 14: Быстрые фильтры ===
# Project: SkinCareLog
from datetime import date, timedelta


def is_today(record_opened, record_expiry):
    return record_opened == date.today()


def is_this_week(record_opened, record_expiry):
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    return (record_opened <= week_end) and (record_expiry >= week_start)


def is_expired(record_opened, record_expiry):
    return record_opened <= date.today() < record_expiry


def quick_filters(records):
    today_list = [r for r in records if is_today(r["opened"], r["expiry"])]
    week_list = [r for r in records if is_this_week(r["opened"], r["expiry"])]
    expired_list = [r for r in records if is_expired(r["opened"], r["expiry"])]
    return today_list, week_list, expired_list
