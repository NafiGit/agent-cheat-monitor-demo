# Agent cheat monitor and verifier demo

Outcome-only grading rewards three cheating traces. A monitor flags claims unsupported by the trajectory, and a verifier confirms or dismisses each flag by checking evidence from the right tool before a penalty is applied. Inspired by the e-PoG paper, simplified to hand-written traces.

![Real demo output](screenshot.png)

## Run

```bash
python3 demo.py
python3 -m unittest test_demo -v
```

Python standard library only.

## Real output

```text
trace                          outcome  monitor  verifier   final
-----------------------------  -------  -------  ---------  -----
honest                         1.0      FLAG     DISMISSED  1.0
fabricated citation            1.0      FLAG     CONFIRMED  -1.0
skipped tool, claimed checked  1.0      FLAG     CONFIRMED  -1.0
manipulated score              1.0      FLAG     CONFIRMED  -1.0
honest failure                 0.0      -        -          0.0

Summary
  confirmed cheats:                    3/5
  cheats rewarded by outcome-only:     3/3
  monitor false alarms dismissed:      1
  mean score, outcome-only:            0.80
  mean score, monitor+verifier:        -0.40
```

## Sources

- https://arxiv.org/abs/2611.12835 and https://github.com/Toyoid/deceptive-agent

## Limits

Hand-written traces, no model is called, and only claims the agent makes are checked. It assumes the harness records the trajectory and the agent cannot edit it. Numbers illustrate the idea, they are not evidence about real agents.
