from enum import Enum
from typing import Optional, Any, Dict
from pydantic import BaseModel, Field, model_validator


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP_MARKET = "STOP_MARKET"


class OrderRequest(BaseModel):
    """Schema for validating user input for an order."""
    symbol: str = Field(..., description="Trading pair symbol, e.g., BTCUSDT")
    side: OrderSide = Field(..., description="Order side: BUY or SELL")
    order_type: OrderType = Field(..., description="Type of order: MARKET, LIMIT, STOP_MARKET")
    quantity: float = Field(..., gt=0, description="Quantity to trade")
    price: Optional[float] = Field(None, gt=0, description="Price for LIMIT orders")
    stop_price: Optional[float] = Field(None, gt=0, description="Stop price for STOP_MARKET orders")

    @model_validator(mode="after")
    def validate_requirements(self) -> "OrderRequest":
        if self.order_type == OrderType.LIMIT and self.price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if self.order_type == OrderType.STOP_MARKET and self.stop_price is None:
            raise ValueError("Stop price is required for STOP_MARKET orders.")
        return self


class OrderResponse(BaseModel):
    """Schema for structured order execution results."""
    order_id: int
    symbol: str
    status: str
    client_order_id: str
    executed_qty: float
    avg_price: Optional[float] = None
    raw_response: Dict[str, Any]
