"""Public observations and commands shared by backends and policies."""

from random import uniform

from hamcrest import assert_that, equal_to, is_not

from robocell_core import contracts as c


def test_observations_cannot_expose_private_evidence() -> None:
    grid = c.Grid(c.Point(-1.3, 0.4), 2, 1, 0.25)
    view = c.Observation(
        2.4, c.Pose(-1.2, 0.5, 0.7), c.Map(grid, (-1, 0)), c.Samples((), ())
    )
    assert_that(
        set(view()),
        equal_to({"time", "pose", "map", "samples"}),
        "The policy did not receive exactly the public observation fields",
    )


def test_a_miss_cannot_be_confused_with_no_camera_frame() -> None:
    frame = c.Frame(c.Stamp(2.2, 2.4, c.Pose(-1.1, 0.6, 0.8)), ())
    assert_that(
        c.Samples((frame,), ()),
        is_not(equal_to(c.Samples((), ()))),
        "The missing detection did not retain its exposure",
    )


def test_a_measurement_keeps_capture_and_delivery_separate() -> None:
    stamp = c.Stamp(0.37, 0.53, c.Pose(-0.2, 1.7, 0.61))
    frame = c.Frame(stamp, (c.Detection("blue", c.Point(-0.9, 0.6)),))
    timing = frame()["stamp"]()
    assert_that(
        (timing["captured"], timing["delivered"]),
        equal_to((0.37, 0.53)),
        "The delivered sample did not preserve its original timing",
    )


def test_changing_a_snapshot_cannot_change_the_command() -> None:
    speed = uniform(-0.19, 0.21)
    command = c.Command(speed, -0.07)
    command()["linear"] = speed + 1
    assert_that(
        command()["linear"],
        equal_to(speed),
        "The command did not survive mutation of its snapshot",
    )
