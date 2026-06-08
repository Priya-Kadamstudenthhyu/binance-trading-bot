class TradingBotException(Exception):
    """Base exception for all trading bot errors."""
    pass

class ConfigurationError(TradingBotException):
    """Raised when there is an issue with the configuration (e.g., missing API keys)."""
    pass

class OrderExecutionError(TradingBotException):
    """Raised when an order fails to execute via the Binance API."""
    pass

class ValidationError(TradingBotException):
    """Raised when input validation fails before sending to the API."""
    pass
