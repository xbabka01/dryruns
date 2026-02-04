from collections.abc import Callable
from typing import Concatenate

from .base import CallbackT, MethodDecorator


class DryRunMethod[**P, I, V](MethodDecorator[P, I, V]):
    def in_dryrun(self, instance: I) -> bool:
        return getattr(instance, "dry_run", None) is True

    def on_dry_run(self, method: CallbackT[P, I, V]) -> MethodDecorator[P, I, V]:
        return self.on(self.in_dryrun)(method)


def dry[**P, I, V](method: Callable[Concatenate[I, P], V]) -> DryRunMethod[P, I, V]:
    return DryRunMethod(method=method)
