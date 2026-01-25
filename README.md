# ML Training Tracker Bot

A simple Discord bot to track progress of your Machine Learning training jobs.

## Installation

1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### 1. Discord Token
...
### 2. Application Configuration
...
- `update_interval`: (Optional) Seconds between message updates (default: 30).

## Usage

### Simple Message Test
...

### Live Training Progress (TQDM style)
...

### Metrics & Charts
To log metrics and see live charts in Discord:

1. Install optional dependencies:
   ```bash
   pip install matplotlib psycopg2-binary
   ```
2. Enable in `config.yaml`:
   ```yaml
   plotting:
     enabled: true
     metrics: ["loss", "accuracy"]
     interval: 20  # Update plot every 20 steps
   ```
3. Use `pbar.log()`:
   ```python
   for batch in pbar:
       loss = ...
       pbar.log({"loss": loss})
   ```

## Database Logging (PostgreSQL)
To stream metrics to your RasPi or any PostgreSQL server:

1. Enable in `config.yaml`:
   ```yaml
   database:
     enabled: true
     dsn: "postgresql://user:password@host:port/dbname"
   ```
2. The bot will automatically create the `training_metrics` table if it doesn't exist.