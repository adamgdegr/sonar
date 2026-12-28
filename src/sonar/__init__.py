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

import os

import discord
from dotenv import load_dotenv

from sonar.cogs import load_cogs


class Sonar(discord.Bot):
    def __init__(self) -> None:
        super().__init__(intents=discord.Intents.default(), auto_sync_commands=False)
        self.active_cogs = load_cogs(self)
        self.add_application_command(ping)

    async def sync_global_commands(self) -> None:
        await self.sync_commands(delete_existing=True)
        print("Global commands synced.")

    async def on_ready(self):
        await self.sync_global_commands()
        if self.user is not None:
            print(f"Logged in as {self.user} (ID: {self.user.id})")
        else:
            print("Logged in as Unknown User (ID: Unknown)")
        print("Connected to Discord servers.")


@discord.slash_command(description="Check the bot's Discord gateway latency.")
async def ping(ctx: discord.ApplicationContext) -> None:
    latency_ms = ctx.bot.latency * 1000
    user = ctx.bot.user
    bot_mention = f"<@{user.id}>" if user is not None else "Sonar"

    view = discord.ui.DesignerView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay(
                f"# {bot_mention} Status\n"
                f"<:Discord:1587100493958750218> Latency: `{latency_ms:.0f}ms`\n"
            ),
            discord.ui.Separator(divider=False),
            discord.ui.TextDisplay(
                "### Intergrations (1/1)\n"
                "<:Melonly:1587095561918611456> API: `Connected`\n"
                "-# Melonly integration uses a custom API key for the server provided by the server staff.",
            ),
            discord.ui.Separator(divider=False),
            discord.ui.TextDisplay(
                "### Active Cogs\n"
                f"<:World:1587115494253666554> Active cogs: `{len(ctx.bot.cogs)}`\n"
                "- `Core` cogs are always active and cannot be disabled."
            ), 
            color=16777215,
        ),
    )
    await ctx.respond(view=view)


def main() -> None:
    load_dotenv(".env")
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Set DISCORD_TOKEN before starting the bot.")
    Sonar().run(token)
