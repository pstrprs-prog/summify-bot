from telegram import Bot
import asyncio

TOKEN = "8940168438:AAGkWnsg7N9BhOE0_N4_NLNAN3vdxPozgbQ"

async def main():
    bot = Bot(TOKEN)
    me = await bot.get_me()
    print(me)

asyncio.run(main())