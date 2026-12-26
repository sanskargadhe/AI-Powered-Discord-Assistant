
from dotenv import load_dotenv
import os
import discord
import asyncio

load_dotenv()

from langchain.messages import HumanMessage
from agent import agent


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_message(message):
    if message.author.bot:
        return

    async with message.channel.typing():
        content = message.content

        response = await asyncio.to_thread(
            agent.invoke,
            {"messages": [HumanMessage(content=content)]}
        )

        agent_message = response["messages"][-1].text

        # Check whether the image generation tool was called
        for msg in response["messages"]:
            if getattr(msg, "type", None) == "tool":

                if isinstance(msg.content, str) and msg.content.startswith("IMAGE_FILE:"):
                    image_path = msg.content.replace("IMAGE_FILE: ", "", 1)

                    if os.path.exists(image_path):
                        await message.channel.send(
                            file=discord.File(image_path)
                        )

        # Send normal text response
        if agent_message:
            await message.channel.send(agent_message)


client.run(token=os.getenv("DISCORD_API_KEY"))
