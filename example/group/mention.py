# mentions the user who sent the command
from rubkey import Bot, filters, Metadata

bot = Bot("token_bot")

@bot.on_message(filters.command("start") & filters.group)
async def start(msg):
    text = "hello [ view profile ]"
    meta = Metadata(text)
    meta.add("MentionText", 6, len(text) - 6, mention_text_user_id=msg.sender_id)
    await msg.reply(text, metadata=meta)

bot.run()
