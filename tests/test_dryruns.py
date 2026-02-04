import pytest

from dryruns.dry import DryRunMethod, dry


def test_base_sync() -> None:
    class Test:
        @dry
        def test(self) -> int:
            return 1

    t = Test()
    assert t.test() == 1
    assert isinstance(Test.test, DryRunMethod)


async def test_base_async() -> None:
    class Test:
        @dry
        async def test(self) -> int:
            return 1

    t = Test()
    assert await t.test() == 1
    assert isinstance(Test.test, DryRunMethod)


@pytest.mark.parametrize(
    "dryrun",
    [
        True,
        False,
    ],
)
def test_on_dry_run(dryrun: bool) -> None:
    class Test:
        def __init__(self, dry_run: bool) -> None:
            self.dry_run = dry_run

        @dry
        def x(self) -> bool:
            return False

        @x.on_dry_run
        def _(self) -> bool:
            return True

    t = Test(dryrun)
    assert t.x() == dryrun
    assert isinstance(Test.x, DryRunMethod)
