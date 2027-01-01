# Copyright (C) 2026 Yukihiko Shinoda
"""CLI Runner for argparse."""

from __future__ import annotations

from argparse import ArgumentParser
from argparse import Namespace
from typing import IO
from typing import TYPE_CHECKING
from typing import Any
from typing import Callable
from typing import Mapping
from typing import Sequence

from click import Command
from click.testing import CliRunner

if TYPE_CHECKING:
    from click.testing import Result
    from pytest_mock import MockerFixture


class PartialMockArgumentParser:
    """Partial mock for ArgumentParser."""

    def __init__(self) -> None:
        self.argument_parser = ArgumentParser()
        self.args: Sequence[str] = []

    def parse_args(self) -> Namespace:
        if "--help" in self.args:
            return self.argument_parser.parse_args(self.args)
        args: dict[str, list[Any]] = {arg: [] for arg in self.args}
        return Namespace(**args)


class ArgparseCliRunner(CliRunner):
    """CLI Runner for argparse."""

    def __init__(self, mocker: MockerFixture) -> None:
        self.mocker = mocker
        # Create before patching, since ArgumentParser refers to its own name.
        self.partial_mock = PartialMockArgumentParser()
        super().__init__()

    # Reason: Inherit design of parent class.
    # pylint: disable-next=too-many-arguments,too-many-positional-arguments
    def invoke(  # noqa: PLR0913,PLR0917
        self,
        cli: Callable[[], int],
        args: str | Sequence[str] | None = None,
        # Reason: Inherit design of parent class.
        # pylint: disable-next=redefined-builtin
        input: str | bytes | IO[Any] | None = None,  # noqa: A002
        env: Mapping[str, str | None] | None = None,
        # Reason: Inherit design of parent class.
        catch_exceptions: bool | None = True,  # noqa: FBT001,FBT002
        color: bool = False,  # noqa: FBT001,FBT002
        **extra: Any,  # noqa: ANN401
    ) -> Result:
        """Invoke the function which uses argparse as if it was a Click command.

        This leaves creating Result to Click, since the arguments of its constructor
        differ between Click 8.1 (for Python 3.9 or earlier) and 8.2 or later.
        """
        self.partial_mock.args = (
            [] if args is None else [args] if isinstance(args, str) else args
        )
        self.mocker.patch("argparse.ArgumentParser", return_value=self.partial_mock)
        # The arguments are for argparse, so they aren't passed to Click.
        command = Command("argparse", callback=cli)
        return super().invoke(
            command,
            input=input,
            env=env,
            # None means the default (True), but Click 8.1 doesn't accept it.
            catch_exceptions=catch_exceptions is not False,
            color=color,
            **extra,
        )
