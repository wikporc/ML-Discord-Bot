import time
from src.pbar import DiscordProgressBar

# 1. Initialize your iterable
data = range(100)

# 2. Wrap it with DiscordProgressBar
# It will automatically load your config from config.yaml and .env
pbar = DiscordProgressBar(data, desc="My ML Training")

# 3. Use it in your loop!
for item in pbar:
    # Your training code here
    time.sleep(0.1) 
