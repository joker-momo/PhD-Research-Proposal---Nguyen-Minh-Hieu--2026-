"""Reproduce the synthetic §VI-B pilot and its CSV artifacts."""

import argparse
import csv
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import random
from statistics import mean, median, stdev

import networkx as nx
import simpy

MASTER_SEED = 26106
REPLICATIONS = 12
RELEASE_END_MS = 5000
EVENT_MS = 2000
LINK_RESTORE_MS = 2700
CUTOFF_MS = 5500
DEADLINE_MS = 250
FAULTS = ("no_fault", "planned_departure", "link_interruption", "worker_loss")
POLICIES = ("fixed", "adaptive")
WORKERS = ("primary", "reserve")
COHORTS = ("pending_at_onset", "arrived_after_onset")


@dataclass(frozen=True)
class Request:
    request_id: int
    release_ms: int
    work_ms: int

    @property
    def deadline_ms(self):
        return self.release_ms + DEADLINE_MS


def stream_seed(fault, replicate, stream):
    key = f"{MASTER_SEED}:{fault}:{replicate}:{stream}"
    return int.from_bytes(sha256(key.encode()).digest()[:8], "big")


def request_trace(arrival_seed, work_seed):
    arrivals = random.Random(arrival_seed)
    service = random.Random(work_seed)
    trace = []
    release = 0
    while release < RELEASE_END_MS:
        trace.append(Request(len(trace) + 1, release, service.randint(55, 100)))
        release += arrivals.randint(65, 125)
    return trace


def simulate(trace, fault, policy):
    env = simpy.Environment()
    graph = nx.DiGraph()
    graph.add_nodes_from(("source", "sink", *WORKERS))
    for worker in WORKERS:
        graph.add_edges_from((("source", worker), (worker, "sink")))
    ingress = simpy.Resource(env, capacity=1)
    slots = {worker: simpy.Resource(env, capacity=1) for worker in WORKERS}
    graph_changed = env.event()
    completed = {}
    candidates = WORKERS if policy == "adaptive" else WORKERS[:1]

    def reachable(worker):
        return graph.has_node(worker) and (
            nx.has_path(graph, "source", worker) and nx.has_path(graph, worker, "sink")
        )

    def notify_change():
        nonlocal graph_changed
        graph_changed.succeed()
        graph_changed = env.event()

    def apply_fault():
        yield env.timeout(EVENT_MS)
        if fault == "worker_loss":
            graph.remove_node("primary")
        else:
            graph.remove_edge("primary", "sink")
        notify_change()
        if fault == "link_interruption":
            yield env.timeout(LINK_RESTORE_MS - EVENT_MS)
            graph.add_edge("primary", "sink")
            notify_change()

    def spend_time(worker, duration):
        """Use a fixed-duration stage unless this route becomes unusable."""
        finished = env.timeout(duration)
        while reachable(worker):
            signal = graph_changed
            yield finished | signal
            if not reachable(worker):
                return False
            if finished.processed:
                return True
        return False

    def process(req):
        yield env.timeout(req.release_ms)
        with ingress.request() as slot:
            yield slot
            yield env.timeout(10)

        while True:
            worker = next((node for node in candidates if reachable(node)), None)
            if worker is None:
                yield graph_changed
                continue

            signal = graph_changed
            with slots[worker].request() as slot:
                yield slot | signal
                if not slot.triggered or not reachable(worker):
                    continue
                sent = yield env.process(spend_time(worker, 10))
                if not sent:
                    continue
                ran = yield env.process(spend_time(worker, req.work_ms))
                if not ran:
                    continue
                returned = yield env.process(spend_time(worker, 10))
                if returned:
                    completed[req.request_id] = env.now
                    return

    if fault != "no_fault":
        env.process(apply_fault())
    for req in trace:
        env.process(process(req))
    # Process ordinary events exactly at cutoff, including those they schedule.
    while env.peek() <= CUTOFF_MS:
        env.step()
    return completed


def request_rows(trace, completed):
    rows = []
    for req in trace:
        output_ms = completed.get(req.request_id)
        if req.release_ms >= EVENT_MS:
            cohort = COHORTS[1]
        elif output_ms is None or output_ms >= EVENT_MS:
            cohort = COHORTS[0]
        else:
            cohort = "completed_before_onset"
        rows.append({
            "request_id": req.request_id,
            "release_ms": req.release_ms,
            "worker_service_ms": req.work_ms,
            "original_deadline_ms": req.deadline_ms,
            "cohort": cohort,
            "first_valid_sink_output_ms": output_ms,
            "on_time": int(output_ms is not None and output_ms <= req.deadline_ms),
        })
    return rows


def run_metrics(rows):
    affected = [row for row in rows if row["cohort"] in COHORTS]
    result = {
        "all_arrivals": len(rows),
        "all_on_time": sum(row["on_time"] for row in rows),
        "affected_arrivals": len(affected),
        "affected_on_time": sum(row["on_time"] for row in affected),
        "affected_no_output": sum(row["first_valid_sink_output_ms"] is None for row in affected),
    }
    for cohort in COHORTS:
        eligible = [row for row in affected if row["cohort"] == cohort]
        outputs = [
            row["first_valid_sink_output_ms"] for row in eligible
            if row["first_valid_sink_output_ms"] is not None
        ]
        result[f"{cohort}_arrivals"] = len(eligible)
        result[f"{cohort}_first_output_ms_since_onset"] = min(outputs) - EVENT_MS if outputs else None
    return result


def deadline_difference(fixed, adaptive):
    if not fixed["affected_arrivals"] or fixed["affected_arrivals"] != adaptive["affected_arrivals"]:
        raise ValueError("Affected request denominators must match and be nonzero within a pair")
    return (adaptive["affected_on_time"] - fixed["affected_on_time"]) * 100 / fixed["affected_arrivals"]


def evaluate():
    ledgers, runs, pairs, recovery, contrasts = [], [], [], [], []
    for fault in FAULTS:
        condition_runs = []
        differences = []
        for replicate in range(1, REPLICATIONS + 1):
            seeds = {name: stream_seed(fault, replicate, name) for name in ("arrival", "service", "order")}
            trace = request_trace(seeds["arrival"], seeds["service"])
            ordered = random.Random(seeds["order"]).sample(POLICIES, k=len(POLICIES))
            paired_runs = {}
            eligibility = {}
            pair_id = f"{fault}-{replicate:02d}"
            for order, policy in enumerate(ordered, start=1):
                keys = {"scenario": fault, "pair_id": pair_id, "policy": policy}
                outputs = simulate(trace, fault, policy)
                rows = request_rows(trace, outputs)
                eligibility[policy] = [row["cohort"] for row in rows]
                ledgers.extend(keys | row for row in rows)
                run = keys | {"run_order": order} | run_metrics(rows)
                paired_runs[policy] = run
                condition_runs.append(run)
            if eligibility["fixed"] != eligibility["adaptive"]:
                raise ValueError(f"Mismatched cohort membership: {pair_id}")
            fixed, adaptive = (paired_runs[policy] for policy in POLICIES)
            diff = deadline_difference(fixed, adaptive)
            differences.append(diff)
            pairs.append({
                "scenario": fault, "pair_id": pair_id,
                **{f"{name}_seed": seed for name, seed in seeds.items()},
                "first_policy": ordered[0],
                "affected_requests_per_policy": fixed["affected_arrivals"],
                "fixed_on_time": fixed["affected_on_time"],
                "adaptive_on_time": adaptive["affected_on_time"],
                "adaptive_minus_fixed_pp": round(diff, 6),
            })
        runs.extend(condition_runs)
        contrasts.append({
            "scenario": fault, "pairs": len(differences),
            "mean_paired_difference_pp": round(mean(differences), 6),
            "sd_paired_difference_pp": round(stdev(differences), 6),
            "min_paired_difference_pp": round(min(differences), 6),
            "max_paired_difference_pp": round(max(differences), 6),
        })
        for policy in POLICIES:
            for cohort in COHORTS:
                eligible = [
                    run for run in condition_runs
                    if run["policy"] == policy and run[f"{cohort}_arrivals"] > 0
                ]
                times = [
                    run[f"{cohort}_first_output_ms_since_onset"] for run in eligible
                    if run[f"{cohort}_first_output_ms_since_onset"] is not None
                ]
                recovery.append({
                    "scenario": fault, "policy": policy, "cohort": cohort,
                    "eligible_runs": len(eligible), "recovered_runs": len(times),
                    "no_recovery_runs": len(eligible) - len(times),
                    "median_among_recovered_ms": median(times) if times else None,
                })
    return {
        "requests.csv": ledgers, "runs.csv": runs, "pairs.csv": pairs,
        "deadline_summary.csv": contrasts, "recovery_summary.csv": recovery,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for filename, rows in evaluate().items():
        with (args.output / filename).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
