import time
import math
from src.pbar import DiscordProgressBar

# Mock training loop
def train():
    print("Starting Training with Metrics Simulation...")
    
    total_steps = 50
    pbar = DiscordProgressBar(range(total_steps), desc="Model Training")
    
    for step in pbar:
        # Simulate metrics
        loss = 2.0 * math.exp(-step / 10.0)
        acc = 1.0 - math.exp(-step / 20.0)
        
        # Log to Discord and DB
        pbar.log({
            "loss": loss,
            "accuracy": acc,
            "lr": 0.001
        })
        
        time.sleep(0.5)

if __name__ == "__main__":
    train()
