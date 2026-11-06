import asyncio
import aiohttp
from config import BOT_TOKEN

API_URL = "https://api.revolt.chat"

async def main():
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_TOKEN_HERE":
        print("ERROR ❌: SET BOT TOKEN")
        return
      
    headers = {"x-bot-token": BOT_TOKEN}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(f"{API_URL}/users/@me") as resp:
            if resp.status == 200:
                data = await resp.json()
                print(f"Logged in successfully as: {data.get('username')}")
            else:
                print(f"Connection failed with status code: {resp.status}")

if __name__ == "__main__":
    asyncio.run(main())
