import discord

intents = discord.Intents.default() 
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} olarak giriş yaptık.')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$merhaba'):
        await message.channel.send("Merhaba ben bir chatbotum size nasıl yardımcı olabilirim?")
    elif message.content.startswith('$bye'):
        await message.channel.send("Görüşmek üzeree.. \U0001f642")
    elif message.content.startswith('$Nasılsın?'):
        await message.channel.send("Ben bir yapay zeka botuyum. İnsana ait Duygularım yoktur. Peki sen nasılsın?")
    elif message.content.startswith('Seni kim kurdu?'):
        await message.channel.send("Beni", client.user, "Yani sen kurdun")
    elif message.content.startswith("Seninle neler hakkında konuşabilirim?"):
        await message.channel.send("İstediğin herşeyi! Ama benim kodlarımdaki soruları sadece :]")
    elif message.content.startswith("Bana Kitap önerebilirmisin?"):
        await message.channel.send("Nasıl kitaplar seviyorsun? Mesela roman, çizgi roman, komedi?")
        if message.content.startswith("Roman"):
            await message.channel.send("Harry Potter, İki Yıl Okul Tatili, Balonla Beş hafta gibi şeyler")
        elif message.content.startswith("çizgi roman"):
            await message.channel.send("Action Comics, Spiderman gibi şeyler")
        elif message.content.startswith("komedi"):
            await message.channel.send("Saftirik, Nasrettin Hoca Fıkraları gibi şeyler")


    else:
        await message.channel.send(message.content)

client.run("BOTUNUZUN TOKEN BURADA OLMALIDIR!")
