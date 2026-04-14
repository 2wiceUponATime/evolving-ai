FROM ubuntu

RUN apt-get update && apt-get install curl -y
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"

COPY pyproject.toml .
RUN uv sync && . .venv/bin/activate

RUN mkdir /root/agent
WORKDIR   /root/agent

COPY *.py .
COPY .env .

CMD ["uv", "run", "python", "main.py"]