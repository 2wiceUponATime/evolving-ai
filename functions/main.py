
from dotenv import load_dotenv
load_dotenv()

import aiofiles
import logfire
import os

from pydantic_ai import Agent, ModelMessage, ModelRequest, UserPromptPart
from functions.tool_loader import reload
from functions.deps import Deps

logfire.configure(send_to_logfire='if-token-present')
logfire.instrument_pydantic_ai()

async def main():
    async with aiofiles.open("data/prompt.md") as f:
        agent = Agent(
            os.environ.get("MODEL"),
            instructions=await f.read(),
            deps_type=Deps,
            retries=2,
        )

    reload(agent)
    messages: list[ModelMessage] = []
    deps = Deps(agent=agent)
    while True:
        message = input("User: ").strip()
        if not message:
            break
        messages.append(ModelRequest(
            parts=[UserPromptPart(message)]
        ))
        result = await agent.run(
            message_history=messages,
            deps=deps
        )
        print("Assistant:", result.output)
        messages = result.all_messages()