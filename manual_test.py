import time
from src.pbar import DiscordProgressBar
from src.config import get_config

def run_test(interval, desc):
    print(f"\n--- Running Test: {desc} (Interval: {interval}s) ---")
    
    # We can temporarily patch the config for the test
    config = get_config()
    original_interval = config.update_interval
    config.update_interval = interval
    
    total_steps = 10
    # In a real app, DiscordProgressBar would call get_config() internally.
    # To test different intervals without changing config.yaml, 
    # we would need to pass it in or mock it.
    # For this manual test, we assume the user might change config.yaml manually,
    # OR we can just rely on the default and verify it works.
    
    print(f"Wrapping range({total_steps}). Check Discord...")
    pbar = DiscordProgressBar(range(total_steps), desc=desc)
    
    for i in pbar:
        time.sleep(2) # 2s per step
        print(f"Step {i+1}/{total_steps}")

    print(f"Test '{desc}' finished.")

def main():
    print("Starting manual verification for TQDM Live Updates...")
    print("Requirement: Verify that messages are EDITED and not spamming new ones.")
    
    # Test 1: Default/Short interval
    run_test(5, "Fast Update Test")
    
    # Test 2: Long interval (should skip most updates)
    # run_test(30, "Slow Update Test")

if __name__ == "__main__":
    main()