import discord
import random
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

def load_data():
    triggers = {}
    responses = {}

    with open("triggers.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" in line:
                key, value = line.strip().split("|", 1)
                triggers.setdefault(key, []).append(value.lower())

    with open("responses.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" in line:
                key, value = line.strip().split("|", 1)
                responses.setdefault(key, []).append(value)

    return triggers, responses

triggers, responses = load_data()

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.lower()

    for key, trigger_list in triggers.items():
        if any(trigger in content for trigger in trigger_list):
            if key in responses:
                reply = random.choice(responses[key])
                await message.channel.send(reply)
                break

client.run(TOKEN)
