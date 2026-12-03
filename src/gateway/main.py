"""Runnable main"""

import asyncio
import os

from dotenv import load_dotenv
from meshcore import MeshCore

from .gateway import Gateway


async def main() -> None:
    load_dotenv()
    path = os.getenv("MESH_PATH")
    device = await MeshCore.create_serial(path)
    gateway = Gateway(device)
    await gateway.run()
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
