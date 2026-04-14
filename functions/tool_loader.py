from pydantic_ai import Agent
from functions.deps import Deps
from typing import Callable, Any
from dataclasses import dataclass

import pkgutil
import importlib

@dataclass
class LoadedTool:
    func: Callable[..., Any]
    use_deps: bool = False

tools: list[LoadedTool] = []

def reload_tools():
    tools.clear()
    for info in pkgutil.iter_modules(["functions"]):
        if info.name.startswith("_"):
            continue
        module = importlib.import_module(f"functions.{info.name}")
        if not getattr(module, "is_tool", False):
            continue
        module.main.__name__ = info.name
        use_deps = getattr(module, "use_deps", False)
        tools.append(LoadedTool(
            func=module.main,
            use_deps=use_deps,
        ))
        print("Loaded tool", info.name)

def reload(agent: Agent[Deps]):
    # This is the only way to do it as far as I can tell
    agent._function_toolset.tools = {} # pyright: ignore[reportPrivateUsage]
    reload_tools()
    for tool in tools:
        if tool.use_deps:
            agent.tool(tool.func)
        else:
            agent.tool_plain(tool.func)