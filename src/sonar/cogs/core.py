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

import discord


class Core(discord.Cog):
    """Commands that provide Sonar's core functionality."""

    def __init__(self, bot: discord.Bot) -> None:
        self.bot = bot

    @discord.slash_command(description="View your Discord profile.")
    async def profile(self, ctx: discord.ApplicationContext) -> None:
        """Display basic information about the user running the command."""
        await self._send_profile(ctx, ctx.author)

    @discord.user_command(name="Profile")
    async def profile_user(
        self,
        ctx: discord.ApplicationContext,
        user: discord.Member | discord.User,
    ) -> None:
        """Display basic information about a selected Discord user."""
        await self._send_profile(ctx, user)

    async def _send_profile(
        self,
        ctx: discord.ApplicationContext,
        user: discord.Member | discord.User,
    ) -> None:
        view = discord.ui.DesignerView()
        view.add_item(
            discord.ui.Container(
                discord.ui.Section(
                    discord.ui.TextDisplay(
                        f"# {user.mention}\n"
                        f"<:discord:1587100493958750218> {user.name}, Created on "
                        f"{discord.utils.format_dt(user.created_at, 'D')}\n"
                        "> Waiting for a amazing quote or status...",
                    ),
                    accessory=discord.ui.Thumbnail(
                        str(user.display_avatar.url),
                        description="User's custom Discord profile picture.",
                    ),
                ),
                discord.ui.Separator(
                    divider=False,
                    spacing=discord.SeparatorSpacingSize.large,
                ),
                discord.ui.TextDisplay(f"-# User ID: `{user.id}`"),
                color=16777215,
            ),
        )
        await ctx.respond(view=view)


def setup(bot: discord.Bot) -> None:
    """Register the core cog with the bot."""
    bot.add_cog(Core(bot))
