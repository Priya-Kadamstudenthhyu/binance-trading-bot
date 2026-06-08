import sys
from loguru import logger

def setup_logger():
    """Configures loguru to log to both a file and standard error (optionally)."""
    # Remove default handler
    logger.remove()
    
    # Add file handler for detailed debugging
    logger.add(
        "trading_bot.log",
        rotation="10 MB",
        retention="1 week",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG",
        enqueue=True,
    )
    
    # We do NOT add a default console handler here because we will use Typer/Rich for CLI output.
    # We want the log file to contain everything, but the terminal to stay clean.
    
    return logger

log = setup_logger()
