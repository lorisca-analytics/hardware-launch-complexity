"""Critical path check for the launch network in network.csv.

Days are counted the way the launch plan counts them: a 25-day task that
starts on Day 1 finishes on Day 25. Standard library only, so anyone can run
it with plain Python.

    python schedule/cpm.py            # table, slip table, status check
    python schedule/cpm.py --gate rollout   # certifications gate launch instead
"""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).parent


class NetworkError(ValueError):
    pass


def parse_link(token):
    """'design:SS:19' -> ('design', 'SS', 19). A bare id means finish-to-start, no lag."""
    parts = token.strip().split(":")
    pred = parts[0]
    kind = parts[1] if len(parts) > 1 else "FS"
    lag = int(parts[2]) if len(parts) > 2 else 0
    if kind not in ("FS", "SS"):
        raise NetworkError(f"unknown link type {kind!r} on {token!r}")
    return pred, kind, lag


def load(path=HERE / "network.csv"):
    tasks = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            tid = row["id"].strip()
            if tid in tasks:
                raise NetworkError(f"duplicate id {tid!r}")
            links = [parse_link(t) for t in row["depends_on"].split("|") if t.strip()]
            tasks[tid] = {"name": row["name"], "duration": int(row["duration"]), "links": links}
    validate(tasks)
    return tasks


def validate(tasks):
    """Refuse a network that cannot be scheduled, before any dates are computed."""
    for tid, t in tasks.items():
        if t["duration"] <= 0:
            raise NetworkError(f"{tid}: duration must be positive")
        for pred, _, _ in t["links"]:
            if pred == tid:
                raise NetworkError(f"{tid} depends on itself")
            if pred not in tasks:
                raise NetworkError(f"{tid} depends on missing task {pred!r}")
    order(tasks)


def order(tasks):
    """Topological order. Raises on a cycle, naming the tasks caught in it."""
    done, out = set(), []
    pending = dict(tasks)
    while pending:
        ready = [t for t in pending if all(p in done for p, _, _ in pending[t]["links"])]
        if not ready:
            raise NetworkError("cycle between: " + ", ".join(sorted(pending)))
        for t in ready:
            done.add(t)
            out.append(t)
            del pending[t]
    return out


def schedule(tasks, start_delay=None):
    """Forward and backward pass. start_delay pushes one task's earliest start: {'certifications': 6}."""
    start_delay = start_delay or {}
    seq = order(tasks)
    es, ef = {}, {}
    for t in seq:
        start = 1
        for pred, kind, lag in tasks[t]["links"]:
            start = max(start, es[pred] + lag if kind == "SS" else ef[pred] + 1 + lag)
        es[t] = start + start_delay.get(t, 0)
        ef[t] = es[t] + tasks[t]["duration"] - 1
    end = max(ef.values())

    succs = {t: [] for t in tasks}
    for t in tasks:
        for pred, kind, lag in tasks[t]["links"]:
            succs[pred].append((t, kind, lag))
    ls, lf = {}, {}
    for t in reversed(seq):
        finish = end
        for s, kind, lag in succs[t]:
            if kind == "SS":
                finish = min(finish, ls[s] - lag + tasks[t]["duration"] - 1)
            else:
                finish = min(finish, ls[s] - 1 - lag)
        lf[t] = finish
        ls[t] = finish - tasks[t]["duration"] + 1
    return {t: {"es": es[t], "ef": ef[t], "ls": ls[t], "lf": lf[t], "float": ls[t] - es[t]} for t in seq}, end


def with_gate(tasks, gate):
    """Copy of the network with certifications feeding `gate` instead of mass production."""
    if gate not in tasks:
        raise NetworkError(f"unknown task {gate!r}")
    out = {k: {**v, "links": list(v["links"])} for k, v in tasks.items()}
    out["production"]["links"] = [l for l in out["production"]["links"] if l[0] != "certifications"]
    out[gate]["links"].append(("certifications", "FS", 0))
    return out


def launch_day_after_hold(tasks, task, hold):
    return schedule(tasks, {task: hold})[1]


def work_done(sched, tasks, day):
    """Work-days finished by the end of `day`, summed over all tasks."""
    total = 0
    for t, s in sched.items():
        total += max(0, min(day - s["es"] + 1, tasks[t]["duration"]))
    return total


def spi(tasks, day, start_delay):
    """Schedule performance index from work-days: work done / work planned by `day`."""
    plan, _ = schedule(tasks)
    actual, _ = schedule(tasks, start_delay)
    planned = work_done(plan, tasks, day)
    return work_done(actual, tasks, day) / planned if planned else 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gate", default="production", help="task that certifications must finish before")
    args = ap.parse_args()
    tasks = load()
    if args.gate != "production":
        tasks = with_gate(tasks, args.gate)

    sched, end = schedule(tasks)
    print(f"Launch day: {end}\n")
    print(f"{'task':32s}{'days':>5s}{'start':>7s}{'finish':>8s}{'float':>7s}")
    for t, s in sched.items():
        mark = "  critical" if s["float"] == 0 else ""
        print(f"{tasks[t]['name']:32s}{tasks[t]['duration']:5d}{s['es']:7d}{s['ef']:8d}{s['float']:7d}{mark}")

    print("\nCertification hold (days) -> launch day")
    print("  " + "  ".join(f"{h}->{launch_day_after_hold(tasks, 'certifications', h)}" for h in range(0, 16, 3)))

    hold = 6
    status = 60
    print(f"\nStatus check: certifications start {hold} days late, read on Day {status}")
    print(f"  SPI {spi(tasks, status, {'certifications': hold}):.2f}")
    left = sched["certifications"]["float"] - hold
    print(f"  float left on certifications: {max(left, 0)} days" + (f", launch {-left} days late" if left < 0 else ""))


if __name__ == "__main__":
    main()
