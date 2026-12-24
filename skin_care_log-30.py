# === Stage 30: Сравнение периодов ===
# Project: SkinCareLog
from datetime import date

def compare_periods(opened, expiry, ref_opened, ref_expiry):
    my_opened = date.fromisoformat(opened)
    my_expiry = date.fromisoformat(expiry)
    ref_opened = date.fromisoformat(ref_opened)
    ref_expiry = date.fromisoformat(ref_expiry)

    my_age = (date.today() - my_opened).days
    ref_age = (date.today() - ref_opened).days

    my_days_left = (my_expiry - date.today()).days
    ref_days_left = (ref_expiry - date.today()).days

    my_status = "expired" if my_days_left < 0 else "valid"
    ref_status = "expired" if ref_days_left < 0 else "valid"

    result = {
        "my_age_days": my_age,
        "ref_age_days": ref_age,
        "my_days_left": my_days_left,
        "ref_days_left": ref_days_left,
        "my_status": my_status,
        "ref_status": ref_status,
        "my_fresher_than_ref": my_age < ref_age,
        "my_longer_life_than_ref": (my_expiry - my_opened).days > (ref_expiry - ref_opened).days,
        "my_more_days_left_than_ref": my_days_left > ref_days_left,
        "my_expired": my_status == "expired",
        "ref_expired": ref_status == "expired",
        "both_valid": my_status == "valid" and ref_status == "valid",
    }
    return result

def classify_period(opened, expiry):
    opened = date.fromisoformat(opened)
    expiry = date.fromisoformat(expiry)
    age = (date.today() - opened).days
    days_left = (expiry - date.today()).days
    total = (expiry - opened).days

    if days_left < 0:
        return "expired"
    if age < 30:
        return "fresh"
    if age > total * 0.75:
        return "running_low"
    return "stable"

def period_summary(opened, expiry):
    opened = date.fromisoformat(opened)
    expiry = date.fromisoformat(expiry)
    age = (date.today() - opened).days
    days_left = (expiry - date.today()).days
    return {
        "opened": opened.isoformat(),
        "expiry": expiry.isoformat(),
        "age_days": age,
        "days_left": days_left,
        "total_days": (expiry - opened).days,
        "status": classify_period(opened, expiry),
    }
