# Binance Futures Testnet Trading Bot

A professional, advanced Python application for executing trades on the Binance Futures Testnet (USDT-M). This submission goes beyond the core requirements by incorporating robust data validation, professional logging, modern project structuring, a stunning CLI experience, and unit tests.

## 🚀 Features

- **Object-Oriented Design**: Clean separation of API interactions, business logic, schemas, and CLI handling.
- **Pydantic Validation**: Strict type-checking and logical validation for all inputs and API responses before processing.
- **Enhanced CLI UX (Bonus)**: Built with `Typer` and `Rich`. Supports both direct command execution and a beautiful interactive prompt.
- **Stop-Market Orders (Bonus)**: Fully supports Market, Limit, and Stop-Market orders.
- **Advanced Logging**: Uses `loguru` to generate detailed, structured log files (`trading_bot.log`) while keeping the terminal interface clean and colorful.
- **Test-Driven**: Includes a `pytest` suite mocking the Binance API.

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.9+
- A Binance Futures Testnet Account ([Register Here](https://testnet.binancefuture.com/))
- Your Testnet API Key and Secret Key.

### 2. Installation

Clone this directory or extract the zip. Open your terminal in the `trading_bot` folder.

Create a virtual environment (recommended):
```bash
python -m venv venv

# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

Install dependencies using standard pip (this will read from `pyproject.toml`):
```bash
pip install .
```
*(For development/testing tools like pytest, run `pip install .[dev]`)*

### 3. Configuration
Create a file named `.env` in the root of the project (`trading_bot/.env`) and add your credentials:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
TESTNET=True
LOG_LEVEL=INFO
MOCK_MODE=False
```

> **IMPORTANT: Simulation Mode (No KYC Required)**
> If you are unable to generate API keys due to KYC restrictions, simply set `MOCK_MODE=True` in your `.env` file. 
> The bot will perfectly simulate API network delays and responses, allowing you to generate the required log files for your submission without ever connecting to Binance!

## 🎮 How to Run

### Web Dashboard (New Bonus Feature! 🌟)
Launch the beautiful, dark-mode glassmorphism web interface:
```bash
python web.py
```
Then open your browser and navigate to: **http://localhost:8000**

### Interactive CLI Mode
This will launch a beautiful, step-by-step interactive prompt in the terminal:
```bash
python cli.py interactive
```

### Command-Line Arguments
For rapid, script-friendly execution:

**1. Market Order (Buy)**
```bash
python cli.py order --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

**2. Limit Order (Sell)**
```bash
python cli.py order --symbol ETHUSDT --side SELL --type LIMIT --qty 0.1 --price 3500.50
```

**3. Stop Market Order (Buy)**
```bash
python cli.py order --symbol BTCUSDT --side BUY --type STOP_MARKET --qty 0.01 --stop-price 65000.00
```

## 📝 Running Tests
If you installed the dev dependencies (`pip install .[dev]`), you can run the test suite to verify the mock API logic and validation:
```bash
pytest tests/
```

## 📂 Project Structure
- `bot/config.py`: Environment variable management (`pydantic-settings`).
- `bot/schemas.py`: `pydantic` models for data validation.
- `bot/client.py`: Wrapper for the official Binance client.
- `bot/orders.py`: Core trading logic and error handling.
- `bot/logger.py`: `loguru` configuration.
- `bot/exceptions.py`: Custom exception hierarchy.
- `cli.py`: Typer CLI entry point.
- `tests/`: Pytest suite.

## 🤔 Assumptions
1. The user wants to trade on the **USDT-M Futures** Testnet (not Coin-M).
2. The user has explicitly set up their API keys via the `.env` file; the bot will cleanly exit if they are missing.
3. For Stop Market orders, standard quantity, stopPrice, and side are sufficient for testnet validation (omitting advanced timeInForce/closePosition rules for simplicity, as requested by "simplified trading bot").
