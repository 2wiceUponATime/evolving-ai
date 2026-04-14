from pydantic_ai import RunContext
from functions.deps import Deps
from functions.tool_loader import reload

import aiofiles
import os

is_tool = True
use_deps = True

async def main(ctx: RunContext[Deps], name: str, code: str):
    """
    Create or update a function's Python source code. If a function is to be \
    used as a tool, it should define `is_tool = True` and a `main` function. \
    Note that while functions are called functions, each is its own Python \
    file and therefore can contain multiple globals. Note that `main` cannot \
    be automatically reloaded.

    ```python
    # Non-tool function example
    def my_utility_function():
        pass
        

    # Tool function example
    from functions.my_utility_function import my_utility_function
    is_tool = True

    def main(arg1: str, arg2: int):
        my_utility_function()
        # Return statement is optional
        return "Done"
    ```
    """
    path = os.path.join("functions", name + ".py")
    async with aiofiles.open(path, "w") as f:
        await f.write(code)
    reload(ctx.deps.agent)
    return f"Wrote code to {name}.py"