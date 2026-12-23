import json
import random
from datetime import datetime, timedelta, timezone


def generate_logs(count: int = 100, seed: int = 42):
    rng = random.Random(seed)
    start = datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc)
    logs = []

    for i in range(count):
        ts = (start + timedelta(seconds=i * 15)).isoformat()
        roll = rng.random()
        if roll < 0.7:
            logs.append({"ts": ts, "event": "login_ok", "user": f"user{rng.randint(1, 20)}", "status": 200})
        elif roll < 0.9:
            logs.append({"ts": ts, "event": "login_fail", "user": f"user{rng.randint(1, 20)}", "status": 401})
        else:
            uid = rng.randint(1, 20)
            logs.append({"ts": ts, "event": "id_check", "actor": f"user{uid}", "target": uid + 1, "status": 403})

    return logs


if __name__ == "__main__":
    for item in generate_logs():
        print(json.dumps(item))
