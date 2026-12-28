# Sonar AGENTS.md

## Project Overview

- Sonar is a Pycord Discord bot.
- The application entry point and current slash commands are in `src/sonar/__init__.py`.
- The `bot` UV project script runs `sonar:main`.
- Dependencies are managed with `uv`; the lockfile is `uv.lock`.
- The project targets Python 3.10 or newer, as pinned by `.python-version` and declared in `pyproject.toml`.

## Licensing

- Sonar is licensed under the Apache License, Version 2.0, as provided in `LICENSE`.
- Keep the Apache-2.0 declaration in `pyproject.toml` and the license link in `README.md` when changing project metadata or documentation.
- New source files should include a copyright notice and `SPDX-License-Identifier: Apache-2.0` header where the file format supports comments.
    - Smaller files can use the shortened version of the copyright notice; however, files that are vital to the Sonar runtime or large files are required to include the full header.
- Preserve existing copyright, license, attribution, and NOTICE information when modifying or redistributing files.
- Contributions are accepted under Apache-2.0 unless explicitly stated otherwise in writing.

## Discord Commands

- Register application commands in `Sonar.__init__` with `add_application_command`.
- Global commands are synchronized by the dedicated async `sync_global_commands` method with `delete_existing=True`.
- Keep command synchronization explicit and remove old, unmaintained commands during synchronization.
- The bot disables automatic command synchronization with `auto_sync_commands=False`.

## Component V2

- This project uses Pycord's Component V2 API.
- Build Component V2 messages with `discord.ui.DesignerView` and add top-level components with `view.add_item(...)`.
- Use `discord.ui.TextDisplay` for visible text and `discord.ui.Container` for grouped layouts.
- In Pycord, use `Container(color=...)` for the accent color. `accent_color` is the discord.py spelling and is not accepted here.
- In Pycord, use `Separator(divider=False)` for a non-visible divider. `visible=False` is not accepted.
- Send a Component V2 view without legacy `content`, embeds, stickers, or polls.

## Cloudflare

- Use the `cf` CLI for Cloudflare interactions unless the project contains a Wrangler configuration file.

## Validation

Run these checks from the repository root after making changes:

```sh
uv sync --group dev
.venv/bin/ruff check src
.venv/bin/ty check src
```

For Component V2 changes, also run a small async smoke test that constructs the view and verifies `view.is_components_v2()`.
