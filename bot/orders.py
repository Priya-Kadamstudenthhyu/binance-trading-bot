from typing import Dict, Any
from binance.exceptions import BinanceAPIException, BinanceRequestException

from .client import BinanceTestnetClient
from .schemas import OrderRequest, OrderResponse, OrderType
from .logger import log
from .exceptions import OrderExecutionError


class TradingService:
    """Handles the business logic of placing orders via the Binance client."""

    def __init__(self):
        self._client_wrapper = BinanceTestnetClient()
        self.client = self._client_wrapper.get_client()

    def place_order(self, request: OrderRequest) -> OrderResponse:
        """
        Executes an order on the Binance Futures Testnet based on the validated OrderRequest.
        """
        log.info(f"Preparing to place {request.order_type.value} order for {request.quantity} {request.symbol} ({request.side.value})")
        
        params: Dict[str, Any] = {
            "symbol": request.symbol,
            "side": request.side.value,
            "type": request.order_type.value,
            "quantity": request.quantity,
        }

        if request.order_type == OrderType.LIMIT:
            params["price"] = request.price
            params["timeInForce"] = "GTC"  # Good Till Canceled is standard for LIMIT

        if request.order_type == OrderType.STOP_MARKET:
            params["stopPrice"] = request.stop_price
            # STOP_MARKET also requires closePosition or similar depending on the exact binance testnet rules, 
            # but usually quantity + stopPrice + side is sufficient for a basic stop market order.

        try:
            from .config import settings
            import time
            import random
            
            if settings.MOCK_MODE:
                log.info(f"MOCK_MODE is enabled. Simulating API request to Binance...")
                time.sleep(1) # simulate network delay
                
                simulated_price = request.price if request.price else round(random.uniform(2000, 60000), 2)
                raw_response = {
                    "orderId": random.randint(100000, 999999),
                    "symbol": request.symbol,
                    "status": "NEW",
                    "clientOrderId": f"mock_{int(time.time())}",
                    "executedQty": str(request.quantity),
                    "avgPrice": str(simulated_price)
                }
                log.success(f"Mock Order successfully placed. Order ID: {raw_response.get('orderId')}")
            else:
                log.debug(f"Sending request to Binance API with params: {params}")
                raw_response = self.client.futures_create_order(**params)
                log.success(f"Order successfully placed. Order ID: {raw_response.get('orderId')}")
            
            # Map raw response to structured response
            return OrderResponse(
                order_id=raw_response.get("orderId"),
                symbol=raw_response.get("symbol"),
                status=raw_response.get("status"),
                client_order_id=raw_response.get("clientOrderId"),
                executed_qty=float(raw_response.get("executedQty", 0.0)),
                avg_price=float(raw_response.get("avgPrice", 0.0)) if raw_response.get("avgPrice") else None,
                raw_response=raw_response
            )

        except BinanceAPIException as e:
            log.error(f"Binance API Error: Status {e.status_code} - {e.message}")
            raise OrderExecutionError(f"API Error: {e.message}") from e
        except BinanceRequestException as e:
            log.error(f"Binance Request Error: {str(e)}")
            raise OrderExecutionError("Network/Request error communicating with Binance.") from e
        except Exception as e:
            log.error(f"Unexpected error executing order: {str(e)}")
            raise OrderExecutionError(f"Unexpected error: {str(e)}") from e
