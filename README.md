# Evolving AI

An AI agent that can update its own toolset, meaning growth is only limited by the LLM's intelligence.

## Usage

* Copy `.env.example` to `.env` and modify it based on your AI provider

* Run `reset.sh` to copy source files to the directories that will be used as volumes

Updates to `prompt.md` and files in `functions` are only updated when `reset.sh` is run.

* Run `docker compose run -i main` to run the container in an interactive terminal