"""Motion profiles shared by policy and task."""

from math import inf, nan
from random import uniform

import pytest
from hamcrest import assert_that, equal_to, raises

from robocell_core.limits import Limits


def test_a_profile_keeps_its_limits_when_a_snapshot_changes() -> None:
    speed = uniform(0.13, 0.21)
    limits = Limits(speed, 0.74, 1.32)
    limits()["angular"] = 1.0
    assert_that(
        limits(),
        equal_to({"linear": speed, "angular": 0.74, "acceleration": 1.32}),
        "The profile did not preserve the original motion bounds",
    )


@pytest.mark.parametrize("index", range(3))
@pytest.mark.parametrize("invalid", [0.0, -0.07, inf, -inf, nan])
def test_a_profile_cannot_publish_an_invalid_bound(
    index: int, invalid: float
) -> None:
    bounds = [0.19, 0.79, 1.21]
    bounds[index] = invalid
    assert_that(
        lambda: Limits(*bounds)(),
        raises(ValueError),
        "The profile did not reject an invalid motion bound",
    )
