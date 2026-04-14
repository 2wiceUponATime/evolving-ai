import aiofiles

is_tool = True

async def main(name: str):
    """Read the source code of a function. All tools are also functions by the same name. Example name: read_function"""
    async with aiofiles.open(f"functions/{name}.py") as f:
        return await f.read()