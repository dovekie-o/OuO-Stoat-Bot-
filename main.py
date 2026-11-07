import os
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
            print("(OuO) Sent help response successfully.")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/", lambda req: web.Response(text="(Ou<) I'm running."))
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def main():
    if not BOT_TOKEN:
        print("Ò_Ó: BOT TOKEN IS NOT SET IN RENDER ENVIRONMENT VARIABLES.")
        return

    await start_web_server()

    async with aiohttp.ClientSession() as session:
        client = OuOBot(session, BOT_TOKEN)
        await client.start()

if __name__ == "__main__":
    revolt.utils.run_async(main())
