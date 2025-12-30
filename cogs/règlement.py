import discord
from discord.ext import commands
from datetime import datetime

class ReglementCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command() #règlement
    async def security(self, intéraction: discord.Integration, code: int):
        channel_règlement = self.bot.get_channel(1334893743039320175)

        if code == 9866403785:
            embed = discord.Embed(
                title= "Règlement du serveur SnoopMarc.",
                description= "Bienvenue sur le serveur de **SnoopMarc**",
                color= discord.Color.yellow()
            )
            date = datetime.now().strftime("%d/%m/%Y %H:%M")

            embed.set_author(name= "Snoop Bot", url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")
            embed.add_field(name= "Pour que tout se passe dans la bonne humeur, voici quelques règles simples à suivre.", value= "👇", inline= False)
            embed.add_field(name= "1️⃣ Respect", value= "Chaque membre doit faire preuve de respect, d’écoute et de tolérance envers les autres. Les propos haineux, moqueurs, discriminatoires ou visant à nuire sont strictement interdits.", inline= False)
            embed.add_field(name= "2️⃣ Contenu autorisé", value= "Tout contenu partagé doit rester approprié à tous les âges. Aucun contenu choquant, violent, à caractère sexuel ou illégal ne sera toléré.", inline= False)
            embed.add_field(name= "3️⃣ Langage correct", value= "Un langage poli et lisible est demandé et les insultes sont interdites.", inline= False)
            embed.add_field(name= "4️⃣ Pas de spam ni de flood", value= "Évitez d’envoyer plusieurs messages identiques, de spammer les réactions, ou d’inonder les salons.", inline= False)
            embed.add_field(name= "5️⃣ Utilisation des salons", value= "Chaque salon a un but précis. Merci de publier vos messages dans les canaux correspondants pour garder le serveur organisé.", inline= False)
            embed.add_field(name= "6️⃣ Protection de la vie privée", value= "Ne partagez jamais d’informations personnelles, les vôtres ou celles d’autrui. La sécurité et la confidentialité de chacun sont prioritaires.", inline= False)
            embed.add_field(name= "7️⃣ Publicité et auto-promotion", value= "La promotion de projets, chaînes ou serveurs est autorisée uniquement avec l’accord du staff ou dans les salons prévus à cet effet.", inline= False)
            embed.add_field(name= "8️⃣ Respect du staff", value= "Les décisions des modérateurs et administrateurs doivent être respectées.", inline= False)
            embed.add_field(name= "9️⃣ Sujets sensibles", value= "Les débats politiques, religieux ou tout autre sujet à risque de conflit sont interdies.", inline= False)
            embed.add_field(name= "Profite bien de ton aventure parmi nous", value= "Clique sur la réaction ci-dessous \" ✅ \" et rejoindre la communauté", inline= False)
            embed.set_footer(text= f"{date}", icon_url= "https://cdn.discordapp.com/attachments/1243273974725738629/1421879381240057917/image.png?ex=68daa3dd&is=68d9525d&hm=59c31ee5ac9c17a1dfabadd208a4ee724802be300779396ab54f1b025366637c")

            message = await channel_règlement.send(embed= embed)
            await message.add_reaction("✅")

        else:
            print("")

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload):
        guild = await self.bot.fetch_guild(payload.guild_id)
        member = await guild.fetch_member(payload.user_id)
        role_add = guild.get_role(1299785840985112586)
        role_remove = guild.get_role(1300433503468650577)
        
        if payload.message_id == 1437838608710107197 and payload.emoji.name == "✅":
            await member.add_roles(role_add)
            await member.remove_roles(role_remove)

async def setup(bot):
    await bot.add_cog(ReglementCog(bot))