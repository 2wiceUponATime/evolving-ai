import aiofiles.os

is_tool = True

async def main():
    """
    List all functions. Not all functions are tools; some are only for use in \
    other functions.
    """

    files = await aiofiles.os.listdir("functions")
    return [file.removesuffix(".py") for file in files if file.endswith(".py")]