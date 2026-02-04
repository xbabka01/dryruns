import pytest

from dryruns.base import MethodDecorator, conditional


def test_base_sync() -> None:
    class Test:
        @conditional
        def test(self) -> int:
            return 1

    t = Test()
    assert t.test() == 1
    assert isinstance(Test.test, MethodDecorator)


async def test_base_async() -> None:
    class Test:
        @conditional
        async def test(self) -> int:
            return 1

    t = Test()
    assert await t.test() == 1
    assert isinstance(Test.test, MethodDecorator)


@pytest.mark.parametrize("val", [False, True])
async def test_on_sync(val: bool) -> None:
    class Test:
        def __init__(self, val: bool) -> None:
            self.val = val

        @conditional
        def test(self) -> int:
            return False

        @test.on(lambda self: self.val)
        def _(self) -> int:
            return True

    t = Test(val)
    assert t.test() == val
    assert isinstance(Test.test, MethodDecorator)


@pytest.mark.parametrize("val", [False, True])
async def test_on_async(val: bool) -> None:
    class Test:
        def __init__(self, val: bool) -> None:
            self.val = val

        @conditional
        async def test(self) -> int:
            return False

        @test.on(lambda self: self.val)
        async def _(self) -> int:
            return True

    t = Test(val)
    assert await t.test() == val
    assert isinstance(Test.test, MethodDecorator)
