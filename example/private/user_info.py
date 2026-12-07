# Sends the user's name and sender id in private chat
from rubkey import Bot, filters

bot = Bot("your_token_bot")

@bot.on_message(filters.command("start") & filters.private)
async def start(msg):
    chat = await bot.get_chat(msg.chat_id)
    name = f"{chat.first_name or ''} {chat.last_name or ''}".strip()
    if not name:
        name = "null"
    
    text = (
        f"Your name: {name}\n"
        f"Your sender id: {msg.sender_id}"
    )
    await msg.reply(text)

bot.run()
