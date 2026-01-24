import discord
import asyncio
from src.config import get_config

class BotClient(discord.Client):
    def __init__(self, config, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.config = config

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("------")
        
        channel = self.get_channel(self.config.channel_id)
        if channel:
            try:
                await channel.send("Hello World! This is the ML Training Tracker Bot.")
                print(f"Successfully sent message to channel {self.config.channel_id}")
            except Exception as e:
                print(f"Failed to send message: {e}")
        else:
            print(f"Could not find channel with ID {self.config.channel_id}")

def main():
    try:
        config = get_config()
        
        intents = discord.Intents.default()
        client = BotClient(config=config, intents=intents)
        
        client.run(config.discord_token)
    except Exception as e:
        print(f"Startup error: {e}")

if __name__ == "__main__":
    main()
