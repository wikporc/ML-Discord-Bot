# ML Training Tracker Bot

A Discord bot designed for Machine Learning Engineers to track training progress, visualize metrics live, and archive results to a database—all without leaving your chat app.

![Discord Bot Preview]

## Features

- **Drop-in `tqdm` Replacement**: Wrap your training loop with `DiscordProgressBar` to get live updates.
- **Live Charts**: Automatically generate and upload line charts (e.g., Loss/Accuracy) to Discord.
- **Database Logging**: Stream metrics to any PostgreSQL database for long-term storage.
- **Rate Limit Safe**: Smart throttling ensures your bot stays compliant with Discord API limits.

---

## Prerequisites

- Python 3.8+
- A Discord Account and a Server (where you have admin rights to add a bot)
- (Optional) PostgreSQL server for data archiving

---

## Setup Guide

### 1. Create a Discord Bot
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Click **New Application** and give it a name (e.g., "TrainingTracker").
3. Go to the **Bot** tab:
   - Click **Reset Token** and copy it (keep it secret!).
   - Scroll down to **Privileged Gateway Intents** and enable **Message Content Intent**.
4. Go to **OAuth2 > URL Generator**:
   - Select `bot`.
   - Select permissions: `Send Messages`, `Attach Files`.
   - Copy the URL, open it, and invite the bot to your server.

### 2. Installation
Clone the repository and install dependencies:

```bash
git clone https://github.com/yourusername/ML-Discord-Bot.git
cd ML-Discord-Bot

# Create virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install core dependencies
pip install -r requirements.txt
```

### 3. Configuration
The bot uses environment variables for secrets and a YAML file for settings.

**A. Secrets (.env)**
Copy the example and add your Bot Token:
```bash
cp .env.example .env
```
Edit `.env`:
```env
DISCORD_TOKEN=your_token_from_step_1
```

**B. Settings (config.yaml)**
Copy the example and add your Channel ID (Right-click channel > Copy Channel ID):
```bash
cp config.yaml.example config.yaml
```
Edit `config.yaml`:
```yaml
# Required
channel_id: 123456789012345678
application_id: 987654321098765432 # Found in General Information
update_interval: 10 # Seconds between Discord edits (prevents rate limits)

# Optional: Live Plotting
plotting:
  enabled: true
  metrics: ["loss", "accuracy"] # Keys to plot
  interval: 10 # Generate chart every N steps

# Optional: Database Logging
database:
  enabled: true
  dsn: "postgresql://user:pass@host:5432/dbname"
  table_name: "training_metrics"
```

---

## Usage

### 1. Basic Progress Bar
Just like `tqdm`, but sends updates to Discord.

```python
import time
from src.pbar import DiscordProgressBar

# Auto-loads config from config.yaml
pbar = DiscordProgressBar(range(100), desc="Training Epoch 1")

for step in pbar:
    time.sleep(0.5) 
    # Progress bar updates in Discord every 'update_interval' seconds
```

### 2. Logging Metrics & Plots
Log values to see them in the progress text and generate live charts.

```python
import math
from src.pbar import DiscordProgressBar

pbar = DiscordProgressBar(range(50), desc="Model Training")

for step in pbar:
    # ... training logic ...
    loss = 0.5 * math.exp(-step / 10)
    
    # Log metrics to Discord text, Chart, and Database
    pbar.log({"loss": loss})
```

### 3. Deep Learning Examples

**PyTorch (Computer Vision)**
Wrap your epoch loop to track training loss and accuracy live.

```python
import torch
from src.pbar import DiscordProgressBar

# ... setup model, optimizer, train_loader ...

pbar = DiscordProgressBar(range(num_epochs), desc="Training ResNet")

for epoch in pbar:
    running_loss = 0.0
    for images, labels in train_loader:
        # ... training step ...
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    
    # Log epoch metrics to Discord
    avg_loss = running_loss / len(train_loader)
    pbar.log({"loss": avg_loss, "epoch": epoch})
```

**TensorFlow / Keras (Custom Loop)**
For Keras, using a custom training loop allows easiest integration.

```python
import tensorflow as tf
from src.pbar import DiscordProgressBar

# ... setup model, optimizer, dataset ...

pbar = DiscordProgressBar(range(num_epochs), desc="Training CNN")

for epoch in pbar:
    epoch_loss = 0.0
    for step, (x_batch, y_batch) in enumerate(dataset):
        with tf.GradientTape() as tape:
            logits = model(x_batch, training=True)
            loss_value = loss_fn(y_batch, logits)
        
        grads = tape.gradient(loss_value, model.trainable_weights)
        optimizer.apply_gradients(zip(grads, model.trainable_weights))
        epoch_loss += float(loss_value)

    # Log metrics to Discord
    pbar.log({"loss": epoch_loss / (step + 1)})
```

## Metric Tracking & Customization

The bot is designed to be **metric-agnostic**. You are not limited to a predefined list; any key you pass to `pbar.log()` can be tracked, plotted, and stored.

### Common Metrics for Inspiration:
- **`loss` / `val_loss`**: Standard training/validation loss.
- **`accuracy` / `val_accuracy`**: Classification accuracy.
- **`lr`**: Learning rate (useful for tracking schedules).
- **`epoch`**: Current epoch number.
- **`f1` / `precision` / `recall`**: Advanced classification metrics.
- **`ms_per_batch`**: Performance timing.

### How it works:
1. **In Code**: `pbar.log({"my_custom_metric": 42})`
2. **In Config**: Add `"my_custom_metric"` to the `plotting.metrics` list to see it on the live chart.

---

## Database Guide (PostgreSQL)

If enabled, the bot will automatically create a table (default `training_metrics`) with a JSONB column to store your metrics.

**Connection String (DSN) Format:**
`postgresql://<user>:<password>@<host>:<port>/<dbname>`

**Important:** If your password contains special characters (like `@`, `#`, `:`), you MUST URL-encode them:
- `@` -> `%40`
- `:` -> `%3A`


---

## Troubleshooting

- **"Improper token has been passed"**: Ensure you copied the **Bot Token** from the Bot tab, not the Client Secret or Public Key.
