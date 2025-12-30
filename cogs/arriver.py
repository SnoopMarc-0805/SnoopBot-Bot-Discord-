import discord
import asyncio
from discord.ext import commands
from datetime import datetime

class ArriverCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener() #Arriver d'une personne sur le serveur
    async def on_member_join(self, member: discord.Member):
        channel_arriver = self.bot.get_channel(1348338026014838784)

        role = member.guild.get_role(1300433503468650577)

        await channel_arriver.send(f"Bienvenue {member.mention} !!!")
        await member.add_roles(role)

        embed = discord.Embed(
            title= "Bienvenue sur le serveur de SnoopMarc.",
            description= f"Bonjour {member.mention}, bienvenue. Sur ce serveur tu pourras t'amuser, **participer aux évènement** de SnoopMarc et être **notifier des vidéo et des live** de SnoopMarc.",
            color= discord.Color.green()
        )
        date = datetime.now().strftime("%d/%m/%Y %H:%M")

        embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
        embed.set_image(url="https://cdn.discordapp.com/attachments/1243273974725738629/1421885061732499597/image.png?ex=68daa928&is=68d957a8&hm=ddb2f8f9a6ea9352cbc5b8cea98d0cc0980fa24e2512981b03c182a3a6af8348")
        embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

        await channel_arriver.send(embed= embed)
        await asyncio.sleep(3)

        try:
            embed1 = discord.Embed(
                title= "Salut et bienvenue sur le serveur de **SnoopMarc** !!!",
                description= "Je suis **Snoop Bot, ton guide** sur le serveur officiel de SnoopMarc.",
                color= discord.Color.dark_blue()
            )
            date = datetime.now().strftime("%d/%m/%Y %H:%M")

            embed1.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
            embed1.add_field(name= "Ici, tu retrouveras :", value= "👇", inline= False)
            embed1.add_field(name= "1️⃣", value= "Toutes ces **annonces concernant ses lives et ses vidéos**.", inline= False)
            embed1.add_field(name= "2️⃣", value= "Des **événements spéciaux** auxquels tu pourras participer.", inline= False)
            embed1.add_field(name= "3️⃣", value= "Un espace pour **échanger avec la communauté** et partager de bons moments.", inline= False)
            embed1.add_field(name= "Profite bien de ton aventure parmi nous.", value="Merci à toi de nous avoir rejoint.", inline= False)
            embed1.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

            embed2 = discord.Embed(
                title= "Bienvenue sur le serveur de **SnoopMarc**.",
                description= "Mais avant d'accéder aux serveurs de SnoopMarc. Il va falloir que tu **acceptes le règlement**.",
                color= discord.Color.dark_blue()
            )
            date = datetime.now().strftime("%d/%m/%Y %H:%M")

            embed2.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
            embed2.add_field(name= "Pour accepter le règlement du serveur, il faut :", value= "👇", inline= False)
            embed2.add_field(name= "1️⃣", value= "Aller dans le salon, règlement.", inline= False)
            embed2.add_field(name= "2️⃣", value= "Lire le règlement", inline= False)
            embed2.add_field(name= "3️⃣", value= "Acceptez le règlement en cliquant sur le bouton en bas du règlement", inline= False)
            embed2.add_field(name= "Profite bien de ton aventure parmi nous.", value="Merci à toi de nous avoir rejoint.", inline= False)
            embed2.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")


            await member.send(embed= embed1)
            await asyncio.sleep(5)
            await member.send(embed= embed2)

        except discord.Forbidden:
            await print("")

async def setup(bot):
    await bot.add_cog(ArriverCog(bot))