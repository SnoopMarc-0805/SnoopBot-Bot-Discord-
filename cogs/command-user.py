import discord
from discord.ext import commands
from datetime import datetime
from discord.ui import View, Select

class CommandeUserCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command()
    async def réseaux_sociaux(self, intéraction: discord.integrations):
        channel_commande = self.bot.get_channel(1454036672856461388)

        embed = discord.Embed(
            title= "Réseaux Sociaux",
            description= "Voici la liste de mes réseaux sociaux.",
            color= discord.Color.blue()
        )

        date = datetime.now().strftime("%d/%m/%Y %H:%M")

        embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
        embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

        options = [
            discord.SelectOption(
                emoji= "▶️",
                label= "Youtube",
                description= "Pour avoir acèt a mes vidéos."
            ),
        discord.SelectOption(
                emoji= "🔴",
                label= "Twitch",
                description= "Pour avoir acèt a mes lives."
            )
        ]

        select = Select(
            placeholder="",
            options=options,
            min_values=1,
            max_values=1
        )

            # Quand un utilisateur choisit dans le menu
        async def my_callback(interaction: discord.Interaction):
            choice = interaction.data["values"][0]

            if choice == "Youtube":
                embed = discord.Embed(
                    title= "Youtube",
                    description= "Voici mes deux chaine youtube:",
                    color= discord.Color.red()
                )

                date = datetime.now().strftime("%d/%m/%Y %H:%M")

                embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
                embed.add_field(name= "▶️ SnoopMarc", value= "https://www.youtube.com/@SnoopMarc0805", inline= False)
                embed.add_field(name= "▶️ SnoopMarcProgramation", value= "https://www.youtube.com/@SnoopMarcProgramation", inline= False)
                embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

                await channel_commande.send(embed= embed)

            if choice == "Twitch":
                embed = discord.Embed(
                    title= "Twitch",
                    description= "Voici ma chaine Twitch:",
                    color= discord.Color.purple()
                )

                date = datetime.now().strftime("%d/%m/%Y %H:%M")

                embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
                embed.add_field(name= "🔴 SnoopMarc_tv", value= "https://www.twitch.tv/snoopmarc_tv")
                embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

                await channel_commande.send(embed= embed)

        select.callback = my_callback

        view = View()
        view.add_item(select)

        await channel_commande.send(embed= embed, view=view)

    @discord.app_commands.command()
    async def youtube(self, intéraction: discord.integrations):
        channel_commande = self.bot.get_channel(1454036672856461388)
        
        embed = discord.Embed(
            title= "Youtube",
            description= "Voici mes deux chaine youtube:",
            color= discord.Color.red()
        )

        date = datetime.now().strftime("%d/%m/%Y %H:%M")

        embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
        embed.add_field(name= "▶️ SnoopMarc", value= "https://www.youtube.com/@SnoopMarc0805", inline= False)
        embed.add_field(name= "▶️ SnoopMarcProgramation", value= "https://www.youtube.com/@SnoopMarcProgramation", inline= False)
        embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

        await channel_commande.send(embed= embed)

    @discord.app_commands.command()
    async def twitch(self, intéraction: discord.integrations):
        channel_commande = self.bot.get_channel(1454036672856461388)
        
        embed = discord.Embed(
            title= "Twitch",
            description= "Voici ma chaine Twitch:",
            color= discord.Color.purple()
        )

        date = datetime.now().strftime("%d/%m/%Y %H:%M")

        embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
        embed.add_field(name= "🔴 SnoopMarc_tv", value= "https://www.twitch.tv/snoopmarc_tv")
        embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

        await channel_commande.send(embed= embed)

    @discord.app_commands.command()
    async def nerd(self, intéraction: discord.integrations):
        channel_commande = self.bot.get_channel(1454036672856461388)
        
        embed = discord.Embed(
            title= "Stat pour les nerds",
            description= "🤓👆",
            color= discord.Color.blue()
        )

        date = datetime.now().strftime("%d/%m/%Y %H:%M")

        embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
        embed.add_field(name= "Date de création (Server)", value= "26 Octobre 2025", inline= False)
        embed.add_field(name= "Date de création (Bot)", value= "28 juillet 2025", inline= False)
        embed.add_field(name= "Nombre de role", value= "25", inline= False)
        embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

        await channel_commande.send(embed= embed)

async def setup(bot):
    await bot.add_cog(CommandeUserCog(bot))