# check if the user is a member of the channel
from rubkey import Bot

bot = Bot("token_bot")


@bot.command("start")
async def start(message):
    joined = await bot.check_join("@your_channel", message.sender_id)
    if joined:
        await message.reply("you are a member of the channel")
    else:
        await message.reply("you are not a member of the channel")


bot.run()
