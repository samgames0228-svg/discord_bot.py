import discord
from discord.ext import commands
import random

# Enable message content intent
intents = discord.Intents.default()
intents.message_content = True

# Create the bot
bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# $flip → flip a coin function
@bot.command()
async def flip(ctx):
    result = random.choice(["HEADS", "TAILS"])
    await ctx.send(result)

# $emoji -> random emoji function
@bot.command()
async def emoji(ctx):
    emojis = ["😀", "😊", "😆", "🤣", "🤖", "👾", "🤔", "😎", "🥳"]
    await ctx.send(random.choice(emojis))

# $hello -> say hi back
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

# $heh + number -> repeat "he" n times
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

# $8ball + question -> 8 ball answers question
@bot.command(name="8ball")
async def eight_ball(ctx, *, question):
    responses = [
    "Yes.",
    "No.",
    "Maybe.",
    "Definitely!",
    "Absolutely not.",
    "Ask again later.",
    "It is certain.",
    "Very doubtful.",
    "I refuse to answer that.",
    "That information is classified.",
    "Why would you ask me that?"
    ]
    await ctx.send(f"🎱 Question: {question}\nAnswer: {random.choice(responses)}")

# $rps + choice -> play rock paper scissors with the player
@bot.command()
async def rps(ctx, choice: str):
    choices = ["rock", "paper", "scissors"]
    bot_choice = random.choice(choices)
    choice = choice.lower()

    if choice not in choices:
        await ctx.send("Please choose: rock, paper, or scissors.")
        return

    win_lines = [
        "u won!! :D",
        "rematch??",
        "no fair! :(",
        "ggwp bro!",
    ]

    lose_lines = [
        "u lose!! >:)",
        "git gud, nub!!",
        "skill issue detected!!!",
        "get rekt bozo! XD",
    ]

    tie_lines = [
        "its a tie :/",
        "we're evenly matched!! :o",
        "try again!! :)",
    ]

    if choice == bot_choice:
        result = random.choice(tie_lines)
    elif (
        (choice == "rock" and bot_choice == "scissors") or
        (choice == "paper" and bot_choice == "rock") or
        (choice == "scissors" and bot_choice == "paper")
    ):
        result = random.choice(win_lines)
    else:
        result = random.choice(lose_lines)

    await ctx.send(
        f"You chose **{choice}**\n"
        f"I chose **{bot_choice}**\n"
        f"{result}"
    )

@rps.error
async def rps_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Usage: `$rps rock`, `$rps paper`, or `$rps scissors`")

# $roll -> random number from 1 to 6
@bot.command()
async def roll(ctx):
    result = random.randint(1, 6)
    await ctx.send(f"🎲 You rolled a **{result}**")

# Running the bot with the token
bot.run("CHATBOT TOKEN")
