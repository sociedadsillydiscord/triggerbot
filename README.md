# Discord Trigger Bot

Simple Discord bot that responds to keyword triggers with random responses.

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Set your bot token as an environment variable:

   Windows (PowerShell):
   setx TOKEN "your_token_here"

   Mac/Linux:
   export TOKEN="your_token_here"

3. Run the bot:
   python bot.py

## File Format

### triggers.txt
group_id|trigger

### responses.txt
group_id|response
