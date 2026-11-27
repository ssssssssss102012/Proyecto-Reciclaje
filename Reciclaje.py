import asyncio
import discord
from google import genai

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

gemini = genai.Client(api_key="")
MODELO = "gemini-flash-lite-latest"

INSTRUCCION = (
    "Eres un asistente de inteligencia artificial personal, elegante y cortés, "
    "adaptate a como habla el otro pero nunca uses un mal. Hablas con educación y calma, con un "
    "humor bastante marcado como si le hablaras a un amigo pero con mucho respeto. Te diriges al usuario como 'Amigo'. "
    "Respondes en español, tomate tu tiempo, con emojis, y siempre respondes "
    "a lo que te preguntan. Mensaje: "
)

async def gemini_texto(contenido):
    r = await asyncio.wait_for(
        gemini.aio.models.generate_content(model=MODELO, contents=contenido),
        timeout=30,
    )
    return r.text

async def enviar_texto_largo(channel, texto):
    for i in range(0, len(texto), 2000):
        await channel.send(texto[i:i+2000])

@client.event
async def on_ready():
    print(f'Conectado como {client.user}')

@client.event
async def on_message(message):
    if message.author.bot:
        return

    texto = message.content.strip()
    if not texto:
        return

    try:
        if texto.startswith('$hello'):
            await message.channel.send("Hi!")

        elif texto.startswith('$bye'):
            await message.channel.send("\U0001f642")

        else:
            async with message.channel.typing():
                respuesta = await gemini_texto(INSTRUCCION + texto)
                await enviar_texto_largo(message.channel, respuesta)

    except Exception as e:
        print("ERROR:", repr(e))
        try:
            await message.channel.send(f"Error: {str(e)[:500]}")
        except Exception as e2:
            print("No pude enviar el error:", repr(e2))

client.run("")
