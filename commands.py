async def handle_command(content, channel_id, session, API_URL):
    if content in ("ouo/help", "ouo/cmds"):
        help_text = (
            "# (ŌuŌ)\n"
            "> ## **Okay, here's my commands:**\n"
            "─────────────────────────────\n"
            "> ### 🛠️- Utilities:\n"
            "• **'ouo/help'** or **'ouo/cmds'** - *Shows the command list.*\n"
            "─────────────────────────────\n"
        )
        
        url = f"{API_URL}/channels/{channel_id}/messages"
        payload = {"content": help_text}
        async with session.post(url, json=payload) as post_resp:
            print(f"(ÒuÓ) Help command response status: {post_resp.status}")
