# Nine-minute defence: one excuse, delivered before the alarm regroups.
import os as _nine_minute_os

_landlord_clause = "I hit snooze because my dream landlord was losing our argument on a technicality, "
_verdict_clause = "and I refuse to wake up undefeated."
_snooze_dir = _nine_minute_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_nine_minute_os.makedirs(_snooze_dir, exist_ok=True)
with open(_nine_minute_os.path.join(_snooze_dir, "entry.txt"), "w", encoding="utf-8") as _snooze_file:
    _snooze_file.write(_landlord_clause + _verdict_clause + "\n")
