import os
import asyncio
import logging
from typing import Optional
import discord
from discord.ext import commands
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GeminiBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix='!', intents=intents)
        
        # Configure Gemini API
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        
    async def on_ready(self):
        """Called when the bot is ready."""
        logger.info(f'{self.user} has connected to Discord!')
        logger.info(f'Bot is in {len(self.guilds)} guilds')
        
    async def on_message(self, message):
        """Handle incoming messages."""
        # Don't respond to bot messages
        if message.author.bot:
            return
            
        # Process commands first
        await self.process_commands(message)
        
        # If the bot is mentioned or it's a DM, respond with Gemini
        if self.user in message.mentions or isinstance(message.channel, discord.DMChannel):
            async with message.channel.typing():
                try:
                    # Remove bot mention from message content
                    content = message.content.replace(f'<@{self.user.id}>', '').strip()
                    if not content:
                        await message.reply("Hello! Ask me anything and I'll help you using Google's Gemini AI!")
                        return
                    
                    # Get response from Gemini
                    response = await self.get_gemini_response(content)
                    
                    # Split long responses into chunks (Discord has 2000 char limit)
                    if len(response) > 2000:
                        chunks = [response[i:i+1900] for i in range(0, len(response), 1900)]
                        for chunk in chunks:
                            await message.reply(chunk)
                    else:
                        await message.reply(response)
                        
                except Exception as e:
                    logger.error(f"Error processing message: {e}")
                    await message.reply("Sorry, I encountered an error while processing your request.")
    
    async def get_gemini_response(self, prompt: str) -> str:
        """Get response from Gemini API."""
        try:
            # Run the blocking API call in a thread pool
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None, 
                lambda: self.model.generate_content(prompt)
            )
            return response.text
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return "Sorry, I'm having trouble connecting to the AI service right now."

    @commands.command(name='chat')
    async def chat_command(self, ctx, *, message: str):
        """Chat with the AI using a command."""
        async with ctx.typing():
            try:
                response = await self.get_gemini_response(message)
                
                if len(response) > 2000:
                    chunks = [response[i:i+1900] for i in range(0, len(response), 1900)]
                    for chunk in chunks:
                        await ctx.send(chunk)
                else:
                    await ctx.send(response)
                    
            except Exception as e:
                logger.error(f"Error in chat command: {e}")
                await ctx.send("Sorry, I encountered an error while processing your request.")
    
    @commands.command(name='help_bot')
    async def help_bot(self, ctx):
        """Show help information."""
        embed = discord.Embed(
            title="Discord Gemini Bot Help",
            description="I'm a Discord bot powered by Google's Gemini AI!",
            color=0x00ff00
        )
        embed.add_field(
            name="How to use:",
            value="• Mention me (@bot) in any message\n• DM me directly\n• Use `!chat <your message>`",
            inline=False
        )
        embed.add_field(
            name="Commands:",
            value="`!chat <message>` - Chat with AI\n`!help_bot` - Show this help",
            inline=False
        )
        await ctx.send(embed=embed)

def main():
    """Main function to run the bot."""
    discord_token = os.getenv('DISCORD_TOKEN')
    if not discord_token:
        raise ValueError("DISCORD_TOKEN environment variable is required")
    
    bot = GeminiBot()
    bot.run(discord_token)

if __name__ == "__main__":
    main()