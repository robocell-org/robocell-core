# RoboCell Core

Core supplies typed Python ports and immutable measurements. It runs on Python
3.12 or later using only the standard library. Install with `python -m pip install .`.

See the [release guide](RELEASE.md) for compatible package revisions,
installation options, verification results and rollback.

## Contracts

- `robocell_core.contracts.Policy` accepts a delivered `Observation` and returns
  a `Command` or an `Action` with diagnostics. Reset the policy for each trial.
  Calling a record returns a detached snapshot. Scenario geometry, true poses,
  reasons for misses and future trajectories stay with the evaluator.
- Positions are metres. Positive yaw rotates counterclockwise from +x toward +y.
  Commands request forward m/s and yaw rad/s. A grid starts at its lower left.
  Cells use row-major order with columns along +x and rows along +y. Occupancy
  codes are -1 for unknown, 0 for free and 100 for occupied.
- `robocell_core.limits.Limits(linear, angular, acceleration)` holds finite,
  positive maxima for forward speed (m/s), yaw rate (rad/s) and yaw acceleration
  (rad/s²). The application selects a profile for the policy and the task.
  Calling it validates the bounds and returns a detached snapshot with those
  three keys. Invalid bounds raise `ValueError`.
- Times in observations, sensor stamps and forecasts are seconds. Use capture
  time for measurement history and delivery time to decide availability. An
  empty frame sequence means no delivery. An empty detection sequence inside
  a delivered frame means a sampled miss. Missing predictions stay absent.
- `episode.Plant` is the Recovery-v0 backend port. Reset starts at time zero.
  Each step advances one decision interval. Close releases backend resources.
  A reading contains time in seconds, estimated pose, occupancy cells and the
  fresh camera frame. A missing frame is `()`. A sampled miss is `(capture, ())`.
  Bench owns task validation, reward, termination and Gymnasium conversion.
- `clock`, `searching`, `seeking`, `estimating`, `forecasting`, `predicting` and
  `recovering` preserve the production tuple contracts. Timestamps and deadlines
  here are integer nanoseconds. Track positions use odometry. A map snapshot
  supplies explicit frame projections. `space` and `passages` describe cells
  and reachable regions. `recovering.Plans` accepts cancellable requests.
  Consume only matching results before expiry and wait for release before reuse.

## Checks

Run these commands in a fresh virtual environment.

```sh
python -m pip install '.[dev]'
python -m pytest
ruff check .
ruff format --check .
mypy --strict src tests
python -m pytest --eo -o required_plugins=pytest-eo==0.7.0 -o python_files= -q --tb=short
python -m build
```

## Source provenance

The ports in `episode.py` and the nine production interface modules come from
[Sim](https://github.com/robocell-org/robocell-sim/tree/cf34c64e539e5fe407fe1735e0603d92ac1a093c/src/robocell_sim/robocell_sim),
including `robot/interfaces`. Their imports now refer to Core. See [LICENSE](LICENSE)
for the original Apache License 2.0.

The controller records in `model/` and the policy in `contracts.py` come from
[Lite](https://github.com/robocell-org/robocell-lite/tree/d1c11520487fbbf4fc8eba9762d60e4bed7da8e1/src/robocell_lite).
Imports now refer to Core and the export list includes only controller contracts.
The project owner confirmed authorship of the Lite sources. The referenced
Lite revision has no separate license file. The extraction retains the source
credits and existing terms. It assigns no new license to the Lite material.
