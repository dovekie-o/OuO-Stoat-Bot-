import asyncio
import json
import aiohttp
from aiohttp import web
import os

from commands import handle_command

API_URL = "https://api.revolt.chat"
BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def handle_health_check(request):
    return web.Response(text="(Ou<) I'm running.")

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
        print("Ò_Ó: Did you even set up the bot token?")
        return

    await start_web_server()

    headers = {"x-bot-token": BOT_TOKEN}
    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(f"{API_URL}/users/@me") as resp:
            if resp.status == 200:
                data = await resp.json()
                print(f"(OuO) I'm logged in as: {data.get('username')}")
            else:
                print(f"(💧ónò) Mission failed: {resp.status}")
                return
                
        async with session.get(f"{API_URL}/") as ws_resp:
            ws_data = await ws_resp.json()
            ws_url = ws_data.get("ws", "wss://ws.revolt.chat")

        async with session.ws_connect(f"{ws_url}?version=1&format=json") as ws:
            # 1. Authenticate the bot token
            await ws.send_json({"type": "Authenticate", "token": BOT_TOKEN})
            print("(📞ÒuÔ) WEBSOCKET CONNECTED - Authenticating...")

            async for msg in ws:
                if msg.type == aiohttp.WSMsgType.TEXT:
                    event = json.loads(msg.data)
                    event_type = event.get("type")
                    
                    if event_type == "Ping":
                        await ws.send_json({"type": "Pong", "data": event.get("data", 0)})
                    
                    elif event_type == "Authenticated":
                        print("(📞ÒuÔ) Authenticated successfully! Starting session sync...")
                        # 2. Required gateway signal to tell Revolt to start pushing events
                        await ws.send_json({"type": "BeginSession"})
                    
                    elif event_type == "MessageCreate":
                        content = event.get("content", "").strip()
                        channel_id = event.get("channel")
                        print(f"(Ō,Ò) I got a message: {content}")
                        
                        await handle_command(content, channel_id, session, API_URL)

if __name__ == "__main__":
    asyncio.run(main())
