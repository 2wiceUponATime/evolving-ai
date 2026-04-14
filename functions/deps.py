from pydantic_ai import Agent
from dataclasses import dataclass

@dataclass
class Deps:
    agent: Agent[Deps]