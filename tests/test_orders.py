import pytest
from unittest.mock import MagicMock
from binance.exceptions import BinanceAPIException

from bot.orders import TradingService
from bot.schemas import OrderRequest, OrderSide, OrderType
from bot.exceptions import OrderExecutionError

@pytest.fixture
def mock_service(mocker):
    # Mock the BinanceTestnetClient completely
    mocker.patch('bot.orders.BinanceTestnetClient')
    service = TradingService()
    # Mock the underlying binance client instance
    service.client = MagicMock()
    return service

def test_place_market_order_success(mock_service):
    # Arrange
    mock_service.client.futures_create_order.return_value = {
        "orderId": 12345,
        "symbol": "BTCUSDT",
        "status": "NEW",
        "clientOrderId": "abc",
        "executedQty": "0",
        "avgPrice": "0.00000"
    }
    
    req = OrderRequest(
        symbol="BTCUSDT",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity=0.01
    )

    # Act
    resp = mock_service.place_order(req)

    # Assert
    assert resp.order_id == 12345
    assert resp.symbol == "BTCUSDT"
    mock_service.client.futures_create_order.assert_called_once_with(
        symbol="BTCUSDT", side="BUY", type="MARKET", quantity=0.01
    )

def test_place_order_api_failure(mock_service):
    # Arrange
    class MockResponse:
        status_code = 400
        text = '{"code":-1121,"msg":"Invalid symbol."}'
        def json(self):
            return {"code": -1121, "msg": "Invalid symbol."}
            
    # Raise a mocked BinanceAPIException
    mock_service.client.futures_create_order.side_effect = BinanceAPIException(
        response=MockResponse(),
        status_code=400,
        text='{"code":-1121,"msg":"Invalid symbol."}'
    )
    
    req = OrderRequest(
        symbol="INVALID",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity=0.01
    )

    # Act & Assert
    with pytest.raises(OrderExecutionError) as exc_info:
        mock_service.place_order(req)
        
    assert "API Error" in str(exc_info.value)
