# Discord Gemini Bot

A Discord bot that integrates with Google's Gemini AI to provide intelligent chat responses.

## Features

- 🤖 Chat with Google's Gemini AI directly in Discord
- 💬 Responds to mentions and direct messages
- 🎯 Command-based interaction with `!chat`
- 📝 Automatic message chunking for long responses
- 🔧 Easy configuration with environment variables

## Setup

### Prerequisites

- Python 3.8 or higher
- Discord Bot Token
- Google Gemini API Key

### Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd discord-gemini-bot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   ```
   
4. Edit `.env` and add your tokens:
   ```env
   DISCORD_TOKEN=your_discord_bot_token_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

### Getting Your Tokens

#### Discord Bot Token
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to the "Bot" section
4. Create a bot and copy the token
5. Enable "Message Content Intent" in bot settings

#### Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key for your environment file

### Bot Permissions

When inviting the bot to your server, make sure it has these permissions:
- Send Messages
- Read Messages
- Use Slash Commands
- Read Message History

## Usage

### Direct Interaction
- **Mention the bot**: `@BotName What's the weather like?`
- **Direct Message**: Send a DM to the bot
- **Command**: `!chat Tell me a joke`

### Commands
- `!chat <message>` - Chat with the AI
- `!help_bot` - Show help information

## Running the Bot

```bash
python src/bot.py
```

## Project Structure

```
discord-gemini-bot/
├── src/
│   └── bot.py          # Main bot code
├── config/             # Configuration files (future use)
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source. Feel free to use and modify as needed.

## Troubleshooting

### Common Issues

1. **Bot doesn't respond**: Check that Message Content Intent is enabled in Discord Developer Portal
2. **API errors**: Verify your API keys are correct and have proper permissions
3. **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

### Logs

The bot logs important events and errors. Check the console output for debugging information.