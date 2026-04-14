from pydantic_ai import RunContext
from functions.deps import Deps
from functions.tool_loader import reload
import aiofiles.os
import os

is_tool = True
use_deps = True

async def main(ctx: RunContext[Deps], name: str):
    """
    Permanently delete a function.
    """
    await aiofiles.os.remove(os.path.join("functions", name + ".py"))
    reload(ctx.deps.agent)
    return f"Deleted {name}.py"