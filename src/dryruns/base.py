from collections.abc import Callable
from types import MethodType
from typing import Any, Concatenate, NamedTuple, Self, overload

type ConditionT[I] = Callable[[I], bool]
type CallbackT[**P, I, V] = Callable[Concatenate[I, P], V]
type MethodT[**P, V] = Callable[P, V]


class Conditional[**P, I, V](NamedTuple):
    condition: ConditionT[I]
    method: CallbackT[P, I, V]


class MethodDecorator[**P, I, V]:
    def __init__(self, method: CallbackT[P, I, V]) -> None:
        """Called on initialisation of descriptor"""
        self.default = method
        self.conditions: list[Conditional[Any, I, V]] = []

    def on(
        self, condition: ConditionT[I]
    ) -> Callable[[CallbackT[P, I, V]], "MethodDecorator[P, I, V]"]:
        def wrapper(fn: CallbackT[P, I, V]) -> MethodDecorator[P, I, V]:
            self.conditions.append(Conditional(condition, fn))
            return self

        return wrapper

    @overload
    def __get__(self, instance: None, owner: type[I]) -> Self:
        """Called when an attribute is accessed via class not an instance"""

    @overload
    def __get__(self, instance: I, owner: type[I]) -> MethodT[P, V]:
        """Called when an attribute is accessed on an instance variable"""

    def __get__(self, instance: I | None, owner: type[I]) -> MethodT[P, V] | Self:
        """Full implementation is declared here"""
        if instance is None:
            return self
        for condition in self.conditions:
            if condition.condition(instance):
                return MethodType(condition.method, instance)
        else:
            return MethodType(self.default, instance)


def conditional[**P, I, V](method: Callable[Concatenate[I, P], V]) -> MethodDecorator[P, I, V]:
    return MethodDecorator(method=method)
