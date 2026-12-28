"""Cog discovery and registration for Sonar."""

# Copyright 2026 Adam Garza
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://apache.org
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# SPDX-License-Identifier: Apache-2.0

from importlib import import_module
from pkgutil import iter_modules
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import discord


def load_cogs(bot: "discord.Bot") -> tuple[str, ...]:
    """Load every cog module in this package and return its names."""
    loaded: list[str] = []
    for module_info in iter_modules(__path__):
        if module_info.name.startswith("_"):
            continue

        module = import_module(f"{__name__}.{module_info.name}")
        setup = getattr(module, "setup", None)
        if setup is None:
            continue

        setup(bot)
        loaded.append(module_info.name)

    return tuple(loaded)
