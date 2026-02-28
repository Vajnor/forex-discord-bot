import discord
import requests
import asyncio
import os

TOKEN = os.getenv("MTQ3NzM2MzU2MjMwNDM3Njk3Ng.G9Mr6c.msWWyYby8jU5InUxgkIHQ_AMAjscCpG_gXRJjU")
CHANNEL_ID = int(os.getenv("1477351882186821846"))
API_KEY = os.getenv("984a2da8624f432a878d83bdb6277fd0")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

async def get_price(symbol):
    url = f"https://api.twelvedata.com/price?symbol={symbol}&apikey={API_KEY}"
    r = requests.get(url).json()
    return r["price"]

async def update_prices():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)
    message = await channel.send("Forex árfolyamok betöltése...")

    while not client.is_closed():
        xau = await get_price("XAU/USD")
        eur = await get_price("EUR/USD")

        content = (
            f"📈 **Forex Live Árfolyamok**\n\n"
            f"🥇 XAU/USD: **{xau}**\n"
            f"💶 EUR/USD: **{eur}**"
        )

        await message.edit(content=content)
        await asyncio.sleep(60)

@client.event
async def on_ready():
    print("Bot online")
    client.loop.create_task(update_prices())

client.run(TOKEN)
