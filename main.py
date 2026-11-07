import os
import asyncio
import aiohttp
import revolt
from aiohttp import web

BOT_TOKEN = os.environ.get("BOT_TOKEN")

class OuOBot(revolt.Client):
    async def on_message_create(self, message: revolt.Message):
        if message.author.bot:
            return

        content = message.content.strip()
        print(f"(Ō,Ò) I got a message: {content}")

        if content in ("ouo/help", "ouo/cmds"):
            help_text = (
                "# (ŌuŌ)\n"
                "> ## **Alright, here are my commands:**\n"
                "─────────────────────────────\n"
                "> ### 🛠️- UTILITIES:\n"
                "• **'ouo/help' or 'ouo/cmds'** - *Shows the command list.*\n"
                "─────────────────────────────\n"
            )
            await message.channel.send(help_text)
            print("(OuO) Help command response status: 200")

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

    async with aiohttp.ClientSession() as session:
        client = OuOBot(session, BOT_TOKEN)
        await client.start()

if __name__ == "__main__":
    asyncio.run(main())
