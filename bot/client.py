from binance.client import Client as BinanceClient
from binance.exceptions import BinanceAPIException, BinanceRequestException
from pydantic import ValidationError as PydanticValidationError

from .config import settings
from .exceptions import ConfigurationError, OrderExecutionError
from .logger import log


class BinanceTestnetClient:
    """Wrapper around the official binance client, strictly configured for Testnet."""
    
    def __init__(self):
        try:
            # We catch pydantic validation errors early if API keys are missing
            api_key = settings.BINANCE_API_KEY
            api_secret = settings.BINANCE_API_SECRET
        except PydanticValidationError as e:
            raise ConfigurationError("Missing or invalid Binance API credentials in environment.") from e

        log.debug("Initializing Binance Client for Testnet...")
        
        self.client = BinanceClient(
            api_key=api_key,
            api_secret=api_secret,
            testnet=settings.TESTNET
        )
        
        if settings.MOCK_MODE:
            log.warning("MOCK_MODE enabled. Bypassing testnet ping verification. API calls will be simulated.")
            return

        # Verify connection
        try:
            self.client.futures_ping()
            log.info("Successfully connected to Binance Futures Testnet.")
        except (BinanceAPIException, BinanceRequestException) as e:
            log.error(f"Failed to connect to Testnet: {str(e)}")
            raise ConfigurationError(f"Failed to connect to Testnet: {str(e)}") from e

    def get_client(self) -> BinanceClient:
        return self.client
