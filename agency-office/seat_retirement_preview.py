"""List seat dependencies in an Office ledger without changing work or access."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys

import agent_access
from profile_work import STAGES
from roadmap_work import WAITING
from work_execution import visible


TERMINAL = frozenset({"Closed", "Stopped", "Quarantined"})
LEGACY_TOWER = ("Worker", "Observer", "Section CEO", "Consultant Room", "Head-Chef Engine", "Owner review")
TYPED_RETURNS = frozenset(STAGES[1:-1])
LEGACY_RETURNS = frozenset(LEGACY_TOWER[1:-1])


def _relationships(seat, run, stages):
    status = run["status"]
    future = stages if status == WAITING else stages[stages.index(status)+1:]
    current = agent_access.eligible(seat, run)
    labels = ["current"] if current else []
    if any(agent_access.eligible(seat, dict(run, status=stage)) for stage in future):
        labels.append("future_stage")
    returns = TYPED_RETURNS if run.get("workflow") in (3, 4) else LEGACY_RETURNS
    if status in returns and agent_access.eligible(seat, dict(run, status="Worker")):
        labels.append("possible_return")
    return labels


def stages_for(run):
    workflow=run.get("workflow")
    return STAGES if workflow in (3,4) else LEGACY_TOWER if workflow==2 else ()


def inspect(conn, identity, seats, departments):
    if not isinstance(identity,str) or identity not in seats:
        raise ValueError("Unknown seat in the current Office directory.")
    seat = seats[identity]
    affected, unknown = [], []
    for run_id, raw in conn.execute("SELECT id,doc FROM runs ORDER BY id"):
        try:
            run = json.loads(raw)
            status = run["status"]
            if status in TERMINAL:
                continue
            stages = stages_for(run)
            if (not stages or run.get("id")!=run_id or run["section"] not in departments or
                (status not in stages and not (run.get("workflow")==4 and status==WAITING))):
                unknown.append(run_id)
                continue
            labels = _relationships(seat, run, stages)
            if not labels:
                continue
            execution = visible(run) or {}
            affected.append(dict(run_id=run_id, section=run["section"], status=status,
                revision=run.get("revision"), relationships=labels,
                held_by_seat=(execution.get("state")=="Claimed" and execution.get("actor")==identity)))
        except (ValueError, KeyError, TypeError, AttributeError):
            unknown.append(run_id)
    return dict(seat_id=identity, role=seat["role"], affected=affected,
                unclassified_open_runs=unknown, action_taken=False)


def preview(source, identity):
    from office import DEPARTMENTS, SEATS

    source = Path(source).absolute()
    if not source.is_file():
        raise FileNotFoundError("An existing Office ledger or snapshot is required.")
    with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True, timeout=2)) as conn:
        conn.execute("PRAGMA query_only=ON")
        return inspect(conn,identity,SEATS,DEPARTMENTS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="An existing Office snapshot or ledger")
    parser.add_argument("--seat", required=True, help="Existing seat ID, for example design/worker-1")
    args = parser.parse_args()
    try:
        result = preview(args.source, args.seat)
    except (OSError, sqlite3.Error, ValueError) as error:
        parser.exit(1, str(error) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
