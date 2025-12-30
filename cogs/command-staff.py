import discord
from discord.ext import commands
from discord import app_commands

class CommandeStaffCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    roles_autorises = [1299773926725128242, 1299774938202247319]

    @discord.app_commands.command()
    @app_commands.choices(
        categorie=[
            app_commands.Choice(name="Vidéo", value="vidéo"),
            app_commands.Choice(name="Live", value="live"),
            app_commands.Choice(name="Short", value="short"),
        ]
    )
    async def youtube_uplode(self, intéraction: discord.integrations, categorie: app_commands.Choice[str], lien: str):
        if (role.id in self.roles_autorises for role in intéraction.user.roles):
            channel_youtube = self.bot.get_channel(1355289085144465608)

            if categorie.name == "Vidéo":
                await channel_youtube.send(f"<@&{1299784760654168145}> **SnoopMarc** vien de sortir une nouvelle vidéo !!!")
                await channel_youtube.send(lien)
            
            if categorie.name == "Live":
                await channel_youtube.send(f"<@&{1299784760654168145}> **SnoopMarc** est actuèllement en live !!!")
                await channel_youtube.send(lien)

            if categorie.name == "Short":
                await channel_youtube.send(f"<@&{1299784760654168145}> **SnoopMarc** vien de sortir un nouveau short !!!")
                await channel_youtube.send(lien)


    @discord.app_commands.command()
    async def twitch_live(self, intéraction: discord.integrations):
        if (role.id in self.roles_autorises for role in intéraction.user.roles):
            channel_twitch = self.bot.get_channel(1355294877683945681)

            await channel_twitch.send(f"<@&{1299780123402174565}> **SnoopMarc** est actuèllement en live !!!")
            await channel_twitch.send("https://www.twitch.tv/snoopmarc_tv")

async def setup(bot):
    await bot.add_cog(CommandeStaffCog(bot))