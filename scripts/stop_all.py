#!/usr/bin/env python3
"""Stop every actuator on a machine. Keep this ready before you command motion.

A motion-service move keeps going after the client that started it disconnects,
so closing your agent does not stop the arm. This does.

Usage:
    export VIAM_API_KEY_ID=...   VIAM_API_KEY=...     # a machine-scoped key
    python scripts/stop_all.py <machine-address>

Needs the Viam Python SDK: pip install viam-sdk
"""
import asyncio
import os
import sys

from viam.robot.client import RobotClient


async def main(address):
    key_id = os.environ.get("VIAM_API_KEY_ID")
    key = os.environ.get("VIAM_API_KEY")
    if not key_id or not key:
        sys.exit("Set VIAM_API_KEY_ID and VIAM_API_KEY first. Don't paste the key into a chat.")
    options = RobotClient.Options.with_api_key(api_key=key, api_key_id=key_id)
    machine = await asyncio.wait_for(RobotClient.at_address(address, options), 30)
    try:
        await asyncio.wait_for(machine.stop_all(), 10)
        print("stop_all sent")
    finally:
        await machine.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    asyncio.run(main(sys.argv[1]))
