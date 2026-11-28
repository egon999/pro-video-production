#!/usr/bin/env python3
"""
Programmatic Google Antigravity SDK example loading the `pro-video-production` skill.
Requires the `google-antigravity` Python package and a valid GEMINI_API_KEY (or Vertex/local config).
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from google.antigravity import Agent, LocalAgentConfig


SKILL_DIR = Path(r"C:\Users\ayush\.agents\skills\pro-video-production")


async def main() -> None:
    config = LocalAgentConfig(
        skills_paths=[str(SKILL_DIR)],
    )

    async with Agent(config) as agent:
        prompt = (
            "I want to produce a 30-second luxury product commercial for a mechanical watch. "
            "Follow your pro-video-production workflow: start with your creative consultation "
            "and run the studio environment probe before proposing a pipeline."
        )
        response = await agent.chat(prompt)
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
