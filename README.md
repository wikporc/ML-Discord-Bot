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
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and add your Discord Bot Token:
```env
DISCORD_TOKEN=your_token_here
```

### 2. Application Configuration
Open `config.yaml` and set the following:
- `channel_id`: The Discord channel ID where the bot should send updates.
- `application_id`: The Discord Application ID (found in the Discord Developer Portal).

Example `config.yaml`:
```yaml
channel_id: 123456789012345678
application_id: 987654321098765432
```

## Running the Bot

To start the bot and send a test message:
```bash
python src/main.py
```

## Testing

Run unit tests for configuration:
```bash
pytest
```