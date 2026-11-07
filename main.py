import asyncio
import aiohttp
from aiohttp import web
import os

API_URL = "https://api.revolt.chat"
BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def handle_health_check(request):
    return web.Response(text="(Ou<) Hell yeah! I'm running")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/", handle_health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def main():
    if not BOT_TOKEN:
        print("Ò_Ó: BOT TOKEN IS NOT SET!")
        return

    await start_web_server()

    headers = {"x-bot-token": BOT_TOKEN}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(f"{API_URL}/users/@me") as resp:
            if resp.status == 200:
                data = await resp.json()
                print(f"(OuO) IM LOGGED IN AS: {data.get('username')}")
            else:
                print(f"(💧ónò) god dammit, mission failed: {resp.status}")
        
        await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
