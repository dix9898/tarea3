import discord
from discord.ext import commands
import requests
import random
import urllib.parse


objetos_reciclables = [
    "papel", "carton", "plastico", "telas"
]


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='?', intents=intents)

def get_reciclaje_info():
    return {
        "mensaje": "♻️ Reciclar ayuda a cuidar el planeta reduciendo residuos y contaminación."

    }
@bot.command()
async def ideas(ctx):
    # Lista de temas para que las imágenes varíen
    temas = [
        "creative recycling crafts",
        "recycling bins for plastic and paper",
        "green earth environment recycling",
        "eco friendly waste management",
        "upcycling plastic bottles into art"
    ]
    
    # Elegimos un tema al azar y un seed aleatorio
    tema_elegido = random.choice(temas)
    seed = random.randint(1, 100000)
    
    # Codificamos el prompt para la URL
    prompt_encoded = urllib.parse.quote(tema_elegido)
    
    # Construimos la URL de Pollinations.ai
    # No requiere API Key, es gratuita y directa
    image_url = f"https://image.pollinations.ai/prompt/{prompt_encoded}?seed={seed}&width=1024&height=1024&nologo=true&file=.png"

    # Creamos un Embed para que se vea profesional
    embed = discord.Embed(
        title="♻️ Idea de Reciclaje",
        description=f"Inspiración del día: *{tema_elegido}*",
        color=discord.Color.green()
    )
    embed.set_image(url=image_url)
    embed.set_footer(text="Generado por IA para fomentar el reciclaje")

    await ctx.send(embed=embed)
@bot.command(name='eco')
async def eco(ctx):
    data = get_reciclaje_info()
    await ctx.send(data['mensaje'])

@bot.command()
async def reciclable(ctx,  objeto: str):

    if objeto in objetos_reciclables:
        await ctx.send(f" Se encontró {objeto} en la lista de reciclables.")
    else:
        await ctx.send(f"{objeto} no está en la lista de reciclables (revisa mayúsculas o espacios).")
