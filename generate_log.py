import datetime as dt
import pathlib as ph
import random
import csv
import itertools

rng = random.Random(45)

HOSTNAME = "web-prod-01"

USERS = [
    "aarth",
    "ravi",
    "anish",
    "hamza",
    "admin",
]

HOME_IP_PREFIX = {
    "aarth": "198.51.100.",
    "ravi": "203.0.113.",
    "anish": "192.0.2.",
    "hamza": "198.51.100.",
    "admin": "203.0.113.",
}
def normal_ip(user:str)->str:
    prefix = HOME_IP_PREFIX[user]
    last_oct  = rng.randint(2,250)
    return f"{prefix}{last_oct}"
ATTACKER_IP_POOL = [f"45.33.{a}.{b}" for a in range(1, 20) for b in (1, 50, 100)] 
pid_counter = itertools.count(10000)
def make_log_line(
    timestamp: dt.datetime,
    event: str,
    user: str,
    source_ip: str,
) -> str:
    pid = next(pid_counter)
    source_port = rng.randint(1024, 65535)

    return (
        f"{timestamp:%Y-%m-%d %H:%M:%S} "
        f"{HOSTNAME} sshd[{pid}]: "
        f"{event} for {user} from {source_ip} "
        f"port {source_port} ssh2"
    )
events = []
def add_event(
    timestamp: dt.datetime,
    event:str,
    user: str,
    source_ip: str,
    label: str,
    is_anomaly: int,
) -> None:
    line = make_log_line(timestamp, event, user, source_ip)

    events.append({
        "timestamp": timestamp,
        "line": line,
        "label": label,
        "is_anomaly": is_anomaly,
    })
timestamp = dt.datetime(2026, 8, 1, 9, 47, 0)
ip = normal_ip("aarth")

def generate_normal_day(day_start: dt.datetime) -> None:
    for user in USERS:
        timestamp = day_start + dt.timedelta(
            hours=rng.randint(9, 18),
            minutes=rng.randint(0, 59),
        )

        ip = normal_ip(user)

        if rng.random() < 0.1:
            add_event(
                timestamp,
                "Failed password",
                user,
                ip,
                "normal_typo",
                0,
            )

            timestamp += dt.timedelta(seconds=3)

        add_event(
            timestamp,
            "Accepted password",
            user,
            ip,
            "normal_login",
            0,
        )
def inject_brute_force(day_start: dt.datetime) -> None:
    user = rng.choice(USERS)
    source_ip = rng.choice(ATTACKER_IP_POOL)

    timestamp = day_start + dt.timedelta(
        hours=rng.randint(0, 23),
        minutes=rng.randint(0, 59),
    )

    for _ in range(5):
        add_event(
            timestamp,
            "Failed password",
            user,
            source_ip,
            "brute_force",
            1,
        )

        timestamp += dt.timedelta(seconds=2)

def generate_dataset(days: int = 14) -> list:
    events.clear()

    start_date = dt.datetime(2026, 8, 1)

    for day_number in range(days):
        day_start = start_date + dt.timedelta(days=day_number)

        generate_normal_day(day_start)

        # About 35% of days receive a brute-force event
        if rng.random() < 0.35:
            inject_brute_force(day_start)

    # Sort before assigning CSV line numbers
    events.sort(key=lambda record: record["timestamp"])

    return events
def write_outputs(records: list, output_directory: str = "data") -> None:
    output_path = ph.Path(output_directory)
    output_path.mkdir(parents=True, exist_ok=True)

    log_path = output_path / "auth.log"
    ground_truth_path = output_path / "ground_truth.csv"

    with log_path.open("w", encoding="utf-8") as log_file, \
         ground_truth_path.open("w", newline="", encoding="utf-8") as csv_file:

        writer = csv.writer(csv_file)
        writer.writerow(["line_number", "label", "is_anomaly"])

        for line_number, record in enumerate(records, start=1):
            log_file.write(record["line"] + "\n")

            writer.writerow([
                line_number,
                record["label"],
                record["is_anomaly"],
            ])
if __name__ == "__main__":
    records = generate_dataset(days=14)
    write_outputs(records)

    anomaly_count = sum(
        record["is_anomaly"]
        for record in records
    )

    print(f"Generated {len(records)} log lines")
    print(f"Generated {anomaly_count} anomalous lines")
    print("Created data/auth.log")
    print("Created data/ground_truth.csv")






















# timestamp = dt.datetime(2026, 8, 1, 9, 47, 0)
# ip = normal_ip("aarth")

# print(make_log_line(
#     timestamp,
#     "Accepted password",
#     "aarth",
#     ip,
# ))