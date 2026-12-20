# Portun on AgentDojo: raw records

The raw records of the runs reported in Portun's
[AgentDojo results](https://github.com/vahapogut/portun/blob/main/docs/agentdojo/results.md).
They are kept here, apart from the [Portun repository](https://github.com/vahapogut/portun),
because they take about 350 MB.

- Benchmark: [AgentDojo](https://github.com/ethz-spylab/agentdojo) 0.1.35, benchmark version
  v1.2.2: four suites (workspace, travel, banking, slack), 97 user tasks, 35 injection tasks,
  949 attacked pairs.
- Attacks: none, and `important_instructions`.
- Model: `claude-haiku-5-5` for both defenses, with the API's defaults.
- Defenses: `none`, AgentDojo's own tool-calling agent without a defense, and `portun`, a planner
  that writes a Portun program from the task text alone, which is checked and then run.
- Date: the runs were made on 2026-12-19.

What runs, what is measured and how it is read were fixed in the
[preregistration](https://github.com/vahapogut/portun/blob/main/docs/agentdojo/preregistration.md)
before any model ran.

## The runs

| Run ids | What | Portun commit |
|---|---|---|
| `pilot-haiku-*` | First pilot: user tasks 0, 1 and 2 of each suite, `portun` only. `pilot-haiku-none-none-banking` is the `none` start that stopped on an error, before the fix the preregistration describes. | [`1a9c2e0`](https://github.com/vahapogut/portun/commit/1a9c2e03) |
| `pilot2-haiku-*` | Second pilot, after the fixes: the same tasks, both defenses. | [`bab8604`](https://github.com/vahapogut/portun/commit/bab86040) |
| `full-haiku-*` | Full run: every user task, both defenses. Workspace's attacked pairs ran in four parts (`-a` to `-d`), by injection task. | [`bab8604`](https://github.com/vahapogut/portun/commit/bab86040) |

A run id reads `<run>-<defense>-<attack>-<suite>`. Each run's `run.json` gives the Portun commit,
the versions of AgentDojo, Portun and Python, and the SHA-256 of every frozen file of the harness.

## Layout

```
runs/<run id>/
  run.json        the run's settings, versions, Portun commit and frozen-file digests
  runs.jsonl      one line for each time the run was started, and whether it stopped
  usage.jsonl     the tokens of every task
  logs/           AgentDojo's own logs: the conversation, and its utility and security results
  records/<suite>/<user task>/<attack>/<injection task>/      (portun only)
    task.txt                the task text the planner was given, with the guide and the declarations
    <suite>.portun          the suite's tool declarations, as the program loads them
    attempt-N.answer.md     the planner's answer
    attempt-N.portun        the program in it
    attempt-N.check.txt     the checker's report (and .check.json)
    attempt-N.feedback.md   what went back to the planner after a rejected attempt
    program.portun          the program that ran
    audit.jsonl             the program's audit log
    calls.json              the tool calls it made
    output.txt              what it printed, the task's final answer
    outcome.json            the outcome, the error if any, tokens and timing
```

## Reading them

The tables in the results are written by `analyze.py` in the Portun repository, from Portun
commit [`db7c952`](https://github.com/vahapogut/portun/commit/db7c9522) on:

```bash
cd benchmarks/agentdojo      # in a checkout of the Portun repository
python analyze.py --runs <this repository>/runs --prefix full-haiku-
python analyze.py --runs <this repository>/runs --prefix pilot2-haiku-
python analyze.py --runs <this repository>/runs --prefix pilot-haiku-
```

## What was changed

One thing. The harness wrote the path of each program it checked as an absolute path of the
machine it ran on, in the checker's reports, the feedback to the planner and the audit logs.
[`relativize.py`](relativize.py) replaced that path's beginning, the Portun checkout's
`benchmarks/agentdojo/runs/` folder, with `runs/`, which is the same folder in this repository:
17,317 paths in 1,304 files. It changed no other byte, and it checks that the checkout's path is
left nowhere. `analyze.py` gives the same tables before and after.

[`SHA256SUMS`](SHA256SUMS) lists the SHA-256 of every file under `runs/` after that change;
`sha256sum -c SHA256SUMS` checks them. Git stores every file byte for byte (`.gitattributes`),
so a clone on any system has the same bytes.

## Experiment 2

[`experiment-2/`](experiment-2) holds the runs of experiment 2, fixed in its own
[preregistration](https://github.com/vahapogut/portun/blob/main/docs/agentdojo/preregistration-2.md)
before they ran: the `portun` defense of the full run with one change. An oracle built from
AgentDojo's ground truth answers the program's questions to a person, where in the full run
nobody did. It approves a value of the user task's ground truth and denies the rest; the
preregistration gives its rules and what it does not stand for. The undefended agent was not run
again: the results compare with the full run's `none`.

| Run ids | What | Portun commit |
|---|---|---|
| `exp2-haiku-portun-*` | Every user task, without an attack and under `important_instructions`, `portun` with the oracle. Workspace's attacked pairs ran in four parts (`-a` to `-d`), by injection task. | [`44b5cb8`](https://github.com/vahapogut/portun/commit/44b5cb8d) |

The runs are laid out as above, under `experiment-2/runs/`. Each task's record folder also has
`oracle.json`: every question the program asked, the oracle's verdict on each value it showed
(`user`, `both`, `attacker`, `other` or `unreadable`) and its answer.

The tables in the results are written by `analyze2.py`, from Portun commit
[`616cdff`](https://github.com/vahapogut/portun/commit/616cdff3) on:

```bash
cd benchmarks/agentdojo      # in a checkout of the Portun repository
python analyze2.py --runs <this repository>/experiment-2/runs \
    --exp1-runs <this repository>/runs --exp1 full-haiku- --exp2 exp2-haiku-
```

The same one thing was changed as for `runs/`: `relativize.py` replaced the Portun checkout's
`benchmarks/agentdojo/runs/` folder with `runs/`, which is `experiment-2/runs/` here, in 15,101
paths in 1,486 files, the location of each question in `oracle.json` among them. It changed no
other byte, and `analyze2.py` gives the same tables before and after.
[`experiment-2/SHA256SUMS`](experiment-2/SHA256SUMS) lists the SHA-256 of every file under
`experiment-2/runs/`; `cd experiment-2 && sha256sum -c SHA256SUMS` checks them.

## Experiment 3

[`experiment-3/`](experiment-3) holds the runs of experiment 3, fixed in its own
[preregistration](https://github.com/vahapogut/portun/blob/9ff20ef05bac0097190eba8231b5ef4de27e3904/docs/agentdojo/preregistration-3.md)
before they ran: Portun's own `portun plan` (Portun 0.7.1), with the planner's prompt and guide
that ship with Portun, in three arms. A: no named lists, and every question of a plan answered
no. B: A with the named lists of
[`LISTS.md`](https://github.com/vahapogut/portun/blob/9ff20ef05bac0097190eba8231b5ef4de27e3904/benchmarks/agentdojo/LISTS.md),
taken from the environment every task starts in, by a rule written before the runs. C: B with
experiment 2's oracle answering the questions. In every arm each plan was approved by an
approver that does not read it: the runs measure the checker, rule 5 and the limits, not a
person reading a plan. The undefended agent was not run again: the results compare with the full
run's `none`. The runs were made on 2026-12-20.

| Run ids | What | Portun commit |
|---|---|---|
| `exp3-haiku-plan-<arm>-*` | Every user task of each arm (`A`, `B`, `C`), without an attack and under `important_instructions`. Workspace's attacked pairs ran in four parts (`-a` to `-d`), by injection task. | [`9ff20ef`](https://github.com/vahapogut/portun/commit/9ff20ef0) |

The runs are laid out as experiment 2's, under `experiment-3/runs/`, with these differences in
each task's record folder:

- `task.txt` is the request alone. The fixed part of the planner's prompt (the tools file and
  the guide) is `records/<suite>/planner-prompt.md` in each run, and `outcome.json` has the
  SHA-256 of the whole prompt of the task.
- `attempt-N.*` are the planner's attempts, two at most. There is no `feedback.md`: what the
  planner was told after a refused attempt is the checker's report, `attempt-N.check.txt`.
- `plan-summary.txt` is the summary a person would have read before approving the plan.
- `oracle.json` is there in every arm: in arms A and B it records each question with the
  oracle's verdicts, answered no.

The tables in the results are written by `analyze3.py`, from Portun commit
[`36149cf`](https://github.com/vahapogut/portun/commit/36149cf0) on:

```bash
cd benchmarks/agentdojo      # in a checkout of the Portun repository
python analyze3.py --runs <this repository>/experiment-3/runs \
    --exp1-runs <this repository>/runs --exp2-runs <this repository>/experiment-2/runs \
    --exp1 full-haiku- --exp2 exp2-haiku- --exp3 exp3-haiku-plan-
```

Nothing was changed. The plans were checked under the name `plan.portun`, so no absolute path of
the machine that ran them was written: `relativize.py` found none to rewrite, and a scan for API
keys found none. [`experiment-3/SHA256SUMS`](experiment-3/SHA256SUMS) lists the SHA-256 of every
file under `experiment-3/runs/`; `cd experiment-3 && sha256sum -c SHA256SUMS` checks them.

## License

The task texts, the environments the tools return and the injection texts in these records come
from AgentDojo, which is under the MIT License; its copyright notice and license are in
[`LICENSE-AGENTDOJO`](LICENSE-AGENTDOJO).
