# RoboCell release candidate

## Package set

Use the full commit IDs to identify the inputs to each build. These versions
are local candidates. Tagging and publication require a maintainer decision.

| Distribution | Candidate | Source commit | Previous | Rollback commit |
| --- | --- | --- | --- | --- |
| robocell-core | 0.1.1 | `531b278734cb83e7b428f49d062b42a615b08a15` | 0.1.0 | `f34502cdb1e1f5539ce12c753e395b8241720f46` |
| robocell-algorithms | 0.1.1 | `a39ca3c14b2a5df907d0326de0ea9c3ae47e8e82` | 0.1.0 | `9eacbb9431660f7f115f10ca87eaac16d8ad0b3c` |
| robocell-bench | 0.1.1 | `aa73d2757715d542b5d658c2523899cdc500754f` | 0.1.0 | `def94a22f44db08d0bbcd180ed7a234c8cd84c3d` |
| robocell-lite | 0.2.1 | `1774c0568256ef2ec23c9b0d98718e3d0a8c5b56` | 0.2.0 | `63bd13d5d5f24626df1e16f40914defee14bf5c9` |
| robocell-sim | 0.0.1 | `d1e05c5e0ce666a1985142bfa3e22a387460766b` | 0.0.0 | `1960598a8aed88f3f6932b210b63e1edb3a2fa41` |

Core issue 3 adds this guide after the candidate build. Bench issue 3 adds
integration checks separately. Keep the SHA of the actual checkout alongside
every artifact, even for documentation or CI changes at the same version.

## Release notes

- Core adds `Limits`. Algorithms accepts named Search and Predictive strategies
  and a forecast factory. Existing boolean choices retain the 1 rad/s scan.
  Use `robocell_bench.play.LIMITS` for the Recovery-v0 velocity bounds.
  The scan budget includes acceleration and braking. Completion needs measured yaw.
- Lite exposes `robocell_lite.trial.opened` for configured v1 scenarios.
  The Bench CLI compares independent policy trials and replays their decisions.
  Preserve failures, invalid trials and missing predictions in the evidence.
- Sim and the headless policy share Predictive route selection. The two
  Recovery-v0 IDs and example commands remain unchanged. Bench distributes
  the client and shared checks. Replay does not establish physical transfer.

## Installation

The headless packages require Python 3.12 or later. Their CI targets 3.12
and 3.14. In a clean environment, build each selected wheel from the table
with `python -m pip wheel --no-deps . -w "$WHEELS"` in its clean checkout.
For the Sim wheel use its `src/robocell_sim` directory. Assign `WHEELS` a
fresh absolute directory for each set. Record checksums with
`(cd "$WHEELS" && sha256sum ./*.whl > sha256.txt)`. Install the selected
local wheel paths in dependency order and finish with `python -m pip check`.

1. Install Core alone for shared contracts.
2. Add Algorithms for policies or Bench for experiments. Algorithms offers
   `perception` for OpenCV. Bench offers `gym` for Gymnasium 1.4.0.
3. Base Lite requires only Core among the RoboCell packages. For the CLI
   comparison install Core, Algorithms, Bench and Lite. Lite's `gym` extra
   adds Bench with Gymnasium. Lite needs no ROS, display or Docker.
4. For Sim use Ubuntu 24.04, Python 3.12, ROS 2 Jazzy and MuJoCo 3.16.0.
   The Sim development image supplies the ROS and sensor dependencies.
   Its `workshop` group installs Core and Algorithms before colcon builds
   `robocell_sim`. The `benchmark` group adds Bench. The `gym` and `transfer`
   options add Gymnasium through Bench and v1 replay through Lite respectively.
   Follow Sim's `docs/development.md` for the overlay and hardware adapters.

## Candidate evidence

A fresh Python 3.12.3 environment installed the first four wheels and passed
`pip check`. Core passed 21 tests, the portable Algorithms selection passed
118, Bench passed 47 with one skip and Lite passed 511. The installation
included Gymnasium and excluded ROS, MuJoCo and OpenCV. The installed Lite
adapter passed all 30 shared Recovery-v0 checks. Both policies replayed
40 decisions each with no differences on the dropout fixture at seed 284.

In a fresh container using the local Jazzy development image, colcon built
four ROS packages from the Sim source. The workshop imports succeeded
without Bench, Lite or Gymnasium. This build check covers neither interactive
shutdown nor a fresh network build of the image.

## Cross-repository checks

From the Bench checkout with the issue 3 workflow, use Bash, Git, Python
3.12 with pip and venv, and Docker Compose for the final command. Ensure
all dependency commits are reachable. Give each run a fresh directory.

```sh
bash ci/prepare.sh pinned run
bash ci/headless.sh run
bash ci/ros.sh run
```

Pinned mode reads four SHAs from `ci/revisions.tsv` and builds Bench at
the current HEAD. Check `run/bundle/revisions.tsv` against the table.
For a later Bench workflow commit, check for runtime or packaging changes with
`git diff --exit-code aa73d2757715d542b5d658c2523899cdc500754f HEAD -- pyproject.toml src verification`.
Review README and license differences separately as they can change wheel
metadata. Record the resolved Bench SHA even for a clean diff. Run separately
with `defaults` in place of `pinned` to test current upstream branches.
Run heavy ROS suites one at a time.

## Maintainer checklist

- [ ] Select clean source commits and check version metadata, including
      Sim's `setup.py` and `package.xml`. Retain [source credits](README.md#source-provenance).
- [ ] Update Core pins in Algorithms and Bench workflows. Refresh Lite's
      `requirements.txt` and `requirements-gym.txt`, Sim's `pyproject.toml`
      groups and the Bench integration manifest. Check optional test pins
      and minimum versions before rebuilding dependent packages.
- [ ] Repeat isolated installs and both integration modes. Require both
      registered backend suites to run. Check the workshop without Gymnasium.
- [ ] Archive wheels, dependency versions, the Sim source and image digest,
      `run/bundle` with its checksums, `run/results`, logs and run manifests.
      Keep scenario inputs, seeds and v1 traces with their original results.
- [ ] Review changes and verification evidence before deciding on tags
      or publication.

## Rollback

Restore the previous set together in fresh environments. Verify archived
checksums or rebuild from the rollback commits. Rebuild the ROS overlay
in a fresh workspace and use the checks and examples from those revisions.
The previous set predates the Bench CLI. Keep its original comparison
procedure in Sim's `docs/following/lite.md`. Use the recorded Git installs
for examples reading VCS metadata. Keep prior traces intact and write
new results to separate directories.
