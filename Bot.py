import discord
from discord.ext import commands
from discord import app_commands

# === KONFIGURACJA ===
TOKEN = "MTQyNDQ1NjA0Njc2MzgzOTU0OA.GDv2ip.kP8WFHn7PAu8hJBtH2P0RTfEVJxcO66-C-VueY"
GUILD_ID = 1410722438366498869  # ID twojego serwera Discord

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="/", intents=intents)


# === EVENT: Po uruchomieniu ===
@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    bot.tree.clear_commands(guild=guild)  # czyści stare komendy (niewidoczne)
    print(f"✅ Zalogowano jako {bot.user}")


# === KOMENDY MEDYCZNE RP ===

@bot.tree.command(name="morfologia", description="Wyniki badań morfologicznych pacjenta", guild=discord.Object(id=GUILD_ID))
async def morfologia(interaction: discord.Interaction, pacjent: str, wyniki: str):
    embed = discord.Embed(title="🩸 Morfologia", color=0x9b59b6)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Wyniki badań", value=wyniki, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="operacja", description="Opis wykonanej operacji", guild=discord.Object(id=GUILD_ID))
async def operacja(interaction: discord.Interaction, pacjent: str, opis: str, lekarz: str, wynik: str):
    embed = discord.Embed(title="🩺 Operacja", color=0x3498db)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Lekarz prowadzący", value=lekarz, inline=False)
    embed.add_field(name="Opis operacji", value=opis, inline=False)
    embed.add_field(name="Wynik", value=wynik, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="intubacja", description="Zapis wykonanej intubacji", guild=discord.Object(id=GUILD_ID))
async def intubacja(interaction: discord.Interaction, pacjent: str, lekarz: str, powod: str):
    embed = discord.Embed(title="💨 Intubacja", color=0xe67e22)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Lekarz", value=lekarz, inline=False)
    embed.add_field(name="Powód", value=powod, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="transfuzja", description="Zapis przetoczenia krwi", guild=discord.Object(id=GUILD_ID))
async def transfuzja(interaction: discord.Interaction, pacjent: str, grupa_krwi: str, ilosc: str, lekarz: str):
    embed = discord.Embed(title="🩸 Transfuzja", color=0xc0392b)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Grupa krwi", value=grupa_krwi, inline=False)
    embed.add_field(name="Ilość krwi", value=ilosc, inline=False)
    embed.add_field(name="Wykonał", value=lekarz, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="hospitalizacja", description="Przyjęcie pacjenta na oddział", guild=discord.Object(id=GUILD_ID))
async def hospitalizacja(interaction: discord.Interaction, pacjent: str, oddzial: str, lekarz: str, powod: str):
    embed = discord.Embed(title="🏥 Hospitalizacja", color=0x2ecc71)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Oddział", value=oddzial, inline=False)
    embed.add_field(name="Lekarz przyjmujący", value=lekarz, inline=False)
    embed.add_field(name="Powód przyjęcia", value=powod, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="przeszczep", description="Zapis przeszczepu organu", guild=discord.Object(id=GUILD_ID))
async def przeszczep(interaction: discord.Interaction, pacjent: str, organ: str, dawca: str, lekarz: str):
    embed = discord.Embed(title="🫀 Przeszczep", color=0xe74c3c)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Organ", value=organ, inline=False)
    embed.add_field(name="Dawca", value=dawca, inline=False)
    embed.add_field(name="Lekarz prowadzący", value=lekarz, inline=False)
    await interaction.response.send_message(embed=embed)


# === KOMENDY RATUNKOWE / SOR ===

@bot.tree.command(name="alarm", description="Ogłoszenie sytuacji krytycznej w szpitalu", guild=discord.Object(id=GUILD_ID))
async def alarm(interaction: discord.Interaction, opis: str):
    embed = discord.Embed(title="🚨 ALARM MEDYCZNY 🚨", description=opis, color=0xff0000)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="karetka", description="Wezwanie karetki z lokalizacją", guild=discord.Object(id=GUILD_ID))
async def karetka(interaction: discord.Interaction, lokalizacja: str, opis: str):
    embed = discord.Embed(title="🚑 Wezwanie Karetki", color=0x1abc9c)
    embed.add_field(name="Lokalizacja", value=lokalizacja, inline=False)
    embed.add_field(name="Opis zdarzenia", value=opis, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="transport_pilny", description="Transport pacjenta w trybie pilnym", guild=discord.Object(id=GUILD_ID))
async def transport_pilny(interaction: discord.Interaction, pacjent: str, cel: str, lekarz: str):
    embed = discord.Embed(title="🚨 Transport Pilny", color=0xf39c12)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Cel transportu", value=cel, inline=False)
    embed.add_field(name="Lekarz odpowiedzialny", value=lekarz, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="resuscytacja_akcja", description="Rozpoczęcie akcji RKO", guild=discord.Object(id=GUILD_ID))
async def resuscytacja_akcja(interaction: discord.Interaction, pacjent: str, lekarz: str, wynik: str):
    embed = discord.Embed(title="❤️‍🩹 Resuscytacja", color=0xe84393)
    embed.add_field(name="Pacjent", value=pacjent, inline=False)
    embed.add_field(name="Lekarz prowadzący", value=lekarz, inline=False)
    embed.add_field(name="Wynik akcji", value=wynik, inline=False)
    await interaction.response.send_message(embed=embed)


# === URUCHOMIENIE ===
bot.run(TOKEN)
