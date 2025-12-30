import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt, IntPrompt
from rich.table import Table
import config
from bot import BasicBot

console = Console()

def welcome_msg():
    console.print(Panel.fit("Binance Testnet Trading Bot", style="bold blue"))

def wake_up_bot():
    try:
        bot = BasicBot(config.API_KEY, config.API_SECRET)
        return bot
    except Exception:
        console.print("[bold red]Failed to initialize bot. Check your credentials in config.py or .env[/bold red]")
        sys.exit(1)

def show_me_the_money(bot):
    usdt_bal, available = bot.count_beans('USDT')
    table = Table(title="Account Balance")
    table.add_column("Asset", style="cyan")
    table.add_column("Total Balance", style="magenta")
    table.add_column("Available", style="green")
    table.add_row("USDT", f"{usdt_bal:.2f}", f"{available:.2f}")
    console.print(table)

def get_inputs_from_dude():
    symbol = Prompt.ask("Enter Symbol", default="BTCUSDT")
    side = Prompt.ask("Enter Side", choices=["BUY", "SELL"], default="BUY")
    quantity = FloatPrompt.ask("Enter Quantity (e.g., 0.01)")
    return symbol, side, quantity

def start_this_mess():
    welcome_msg()
    bot = wake_up_bot()

    while True:
        console.print("\n[bold]Comparison Menu:[/bold]")
        console.print("1. Check Balance")
        console.print("2. Place Market Order")
        console.print("3. Place Limit Order")
        console.print("4. Place Stop-Limit Order")
        console.print("5. Exit")
        
        choice = IntPrompt.ask("Select an option", choices=["1", "2", "3", "4", "5"])

        if choice == 1:
            show_me_the_money(bot)
        
        elif choice == 2:
            symbol, side, quantity = get_inputs_from_dude()
            if Prompt.ask(f"Confirm MARKET {side} {quantity} {symbol}?", choices=["y", "n"]) == "y":
                # bot.place_market_order -> smash_market_button
                bot.smash_market_button(symbol, side, quantity)

        elif choice == 3:
            symbol, side, quantity = get_inputs_from_dude()
            price = FloatPrompt.ask("Enter Limit Price")
            if Prompt.ask(f"Confirm LIMIT {side} {quantity} {symbol} @ {price}?", choices=["y", "n"]) == "y":
                # bot.place_limit_order -> wait_for_price
                bot.wait_for_price(symbol, side, quantity, price)

        elif choice == 4:
            symbol, side, quantity = get_inputs_from_dude()
            price = FloatPrompt.ask("Enter Limit Price")
            stop_price = FloatPrompt.ask("Enter Stop Price")
            if Prompt.ask(f"Confirm STOP-LIMIT {side} {quantity} {symbol} @ {price} (Stop: {stop_price})?", choices=["y", "n"]) == "y":
                # bot.place_stop_limit_order -> do_fancy_order
                bot.do_fancy_order(symbol, side, quantity, price, stop_price)

        elif choice == 5:
            console.print("[yellow]Exiting...[/yellow]")
            break
        
        if Prompt.ask("Continue?", choices=["y", "n"], default="y") == "n":
            break

if __name__ == "__main__":
    try:
        start_this_mess()
    except KeyboardInterrupt:
        console.print("\n[yellow]Bot stopped by user.[/yellow]")
