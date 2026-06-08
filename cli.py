import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm, FloatPrompt
from rich.table import Table
from typing import Optional
from pydantic import ValidationError

from bot.schemas import OrderRequest, OrderSide, OrderType
from bot.orders import TradingService
from bot.exceptions import TradingBotException
from bot.logger import log

app = typer.Typer(help="Professional Binance Futures Testnet Trading Bot CLI")
console = Console()

def print_banner():
    console.print(Panel.fit("[bold blue]Binance Futures Testnet Bot[/bold blue]\n[dim]Professional CLI Trading Tool[/dim]", border_style="blue"))

@app.command()
def order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", "-t", help="MARKET, LIMIT, or STOP_MARKET"),
    qty: float = typer.Option(..., "--qty", "-q", help="Quantity to trade"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Price (required for LIMIT)"),
    stop_price: Optional[float] = typer.Option(None, "--stop-price", help="Stop price (required for STOP_MARKET)")
):
    """Place a direct order using command line arguments."""
    print_banner()
    try:
        req = OrderRequest(
            symbol=symbol.upper(),
            side=OrderSide(side.upper()),
            order_type=OrderType(order_type.upper()),
            quantity=qty,
            price=price,
            stop_price=stop_price
        )
        execute_order(req)
    except ValidationError as e:
        console.print("[bold red]Input Validation Error:[/bold red]")
        for err in e.errors():
            console.print(f" - {err['loc'][0]}: {err['msg']}")
        log.warning(f"CLI validation failed: {e}")
        raise typer.Exit(code=1)
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")
        raise typer.Exit(code=1)

@app.command()
def interactive():
    """Launch an interactive menu to build and place an order."""
    print_banner()
    console.print("[bold green]Welcome to the Interactive Trading Mode![/bold green]")
    
    symbol = Prompt.ask("Enter Symbol", default="BTCUSDT").upper()
    side_str = Prompt.ask("Enter Side", choices=["BUY", "SELL"], default="BUY")
    type_str = Prompt.ask("Enter Order Type", choices=["MARKET", "LIMIT", "STOP_MARKET"], default="MARKET")
    
    qty = FloatPrompt.ask("Enter Quantity (e.g., 0.01)")
    
    price = None
    stop_price = None
    
    if type_str == "LIMIT":
        price = FloatPrompt.ask("Enter Limit Price")
    elif type_str == "STOP_MARKET":
        stop_price = FloatPrompt.ask("Enter Stop Price")

    console.print("\n[bold]Order Summary:[/bold]")
    table = Table(show_header=False, box=None)
    table.add_row("Symbol:", symbol)
    table.add_row("Side:", f"[green]{side_str}[/green]" if side_str == "BUY" else f"[red]{side_str}[/red]")
    table.add_row("Type:", type_str)
    table.add_row("Quantity:", str(qty))
    if price: table.add_row("Price:", str(price))
    if stop_price: table.add_row("Stop Price:", str(stop_price))
    
    console.print(table)
    
    if Confirm.ask("\nProceed with placing this order on Testnet?"):
        try:
            req = OrderRequest(
                symbol=symbol,
                side=OrderSide(side_str),
                order_type=OrderType(type_str),
                quantity=qty,
                price=price,
                stop_price=stop_price
            )
            execute_order(req)
        except ValidationError as e:
            console.print("[bold red]Validation Error:[/bold red]")
            for err in e.errors():
                console.print(f" - {err['loc'][0]}: {err['msg']}")
            log.warning(f"Interactive validation failed: {e}")
            raise typer.Exit(code=1)
    else:
        console.print("[yellow]Order cancelled.[/yellow]")

def execute_order(request: OrderRequest):
    """Internal helper to execute and display results."""
    with console.status("[bold blue]Connecting to Binance Testnet and executing order...", spinner="dots"):
        try:
            service = TradingService()
            response = service.place_order(request)
            
            console.print("\n[bold green]✅ Order Placed Successfully![/bold green]")
            
            result_table = Table(title="Execution Details", style="blue")
            result_table.add_column("Property", style="cyan")
            result_table.add_column("Value", style="magenta")
            
            result_table.add_row("Order ID", str(response.order_id))
            result_table.add_row("Status", response.status)
            result_table.add_row("Symbol", response.symbol)
            result_table.add_row("Executed Qty", str(response.executed_qty))
            if response.avg_price:
                result_table.add_row("Avg Price", str(response.avg_price))
                
            console.print(result_table)
            console.print("\n[dim]Full details saved to trading_bot.log[/dim]")
            
        except TradingBotException as e:
            console.print(f"\n[bold red]❌ Failed to place order:[/bold red] {str(e)}")
            console.print("[dim]Check trading_bot.log for detailed stack traces.[/dim]")
            raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
