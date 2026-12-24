# Sends the channel title and username
from rubkey import Bot, filters

bot = Bot("token_bot")

@bot.on_message(filters.command("start") & filters.channel)
async def start(msg):
    chat = await bot.get_chat(msg.chat_id)
    text = (
        f"title: {chat.title}\n"
        f"username: {chat.username}"
    )
    await msg.reply(text)

bot.run()
