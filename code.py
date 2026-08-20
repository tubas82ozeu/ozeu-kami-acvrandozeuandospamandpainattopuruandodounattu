import asyncio
import random
import discord
from discord import app_commands
from discord.ext import commands
import nest_asyncio

nest_asyncio.apply()

SPAM_MESSAGES = [
  @everyone  ozeu top """raid by amane & ozeu!!! JOIN NOW!!! discord.gg/acvr https://x.gd/E9O0E discord.gg/5ch"""
]

class SpamBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()

bot = SpamBot()

class SpamView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="スパム実行", style=discord.ButtonStyle.danger)
    async def spam_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("メッセージ送信を開始します...", ephemeral=True)
        for _ in range(5):
            msg = random.choice(SPAM_MESSAGES)
            try:
                await interaction.followup.send(msg)
            except Exception:
                break
            await asyncio.sleep(0.1)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name} ({bot.user.id})")
    print("------")

@bot.tree.command(name="spam", description="テスト送信ボタンを表示します（自分にのみ表示）")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def spam(interaction: discord.Interaction):
    view = SpamView()
    await interaction.response.send_message(
        "以下のボタンを押すとテスト送信が始まります。",
        view=view,
        ephemeral=True
    )

TOKEN = ""

async def main():
    async with bot:
        await bot.start(TOKEN)

try:
    asyncio.run(main())
except RuntimeError:
    import logging
    loop = asyncio.get_event_loop()
    loop.create_task(main())
