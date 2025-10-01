import discord
from discord.ext import commands
from deep_translator import GoogleTranslator
import os

intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True

bot = commands.Bot(command_prefix="!", intents=intents)

flags = {
    "🇫🇷": "fr",
    "🇬🇧": "en",
    "🇪🇸": "es",
    "🇩🇪": "de",
    "🇮🇹": "it",
    "🇯🇵": "ja",
    "🇨🇳": "zh-CN"
}

@bot.event
async def on_ready():
    print(f"✅ Bot connecté en tant que {bot.user}")

@bot.event
async def on_reaction_add(reaction, user):
    if user == bot.user:
        return

    emoji = str(reaction.emoji)
    if emoji in flags:
        texte_original = reaction.message.content
        langue_cible = flags[emoji]

        try:
            traduction = GoogleTranslator(source='auto', target=langue_cible).translate(texte_original)
            await reaction.message.reply(f"**Traduction ({emoji}) :** {traduction}")
        except Exception as e:
            await reaction.message.reply(f"⚠️ Erreur de traduction : {e}")

import os
bot.run(os.getenv("TOKEN"))