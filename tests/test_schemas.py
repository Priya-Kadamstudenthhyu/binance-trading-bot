import pytest
from pydantic import ValidationError
from bot.schemas import OrderRequest, OrderSide, OrderType

def test_valid_market_order():
    req = OrderRequest(
        symbol="BTCUSDT",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity=0.01
    )
    assert req.symbol == "BTCUSDT"
    assert req.side == OrderSide.BUY

def test_invalid_limit_order_missing_price():
    with pytest.raises(ValidationError) as exc_info:
        OrderRequest(
            symbol="BTCUSDT",
            side=OrderSide.BUY,
            order_type=OrderType.LIMIT,
            quantity=0.01
        )
    assert "Price is required for LIMIT orders" in str(exc_info.value)

def test_invalid_stop_market_order_missing_stop_price():
    with pytest.raises(ValidationError) as exc_info:
        OrderRequest(
            symbol="BTCUSDT",
            side=OrderSide.SELL,
            order_type=OrderType.STOP_MARKET,
            quantity=0.01
        )
    assert "Stop price is required for STOP_MARKET orders" in str(exc_info.value)
