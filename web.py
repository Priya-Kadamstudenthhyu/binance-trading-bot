from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import ValidationError
import uvicorn

from bot.schemas import OrderRequest
from bot.orders import TradingService
from bot.exceptions import TradingBotException
from bot.logger import log

app = FastAPI(title="Binance Trading Bot UI")

# Mount the static directory to serve HTML, CSS, JS
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.post("/api/order")
def place_order(request: OrderRequest):
    """API Endpoint to place an order from the web UI."""
    try:
        service = TradingService()
        response = service.place_order(request)
        return {"success": True, "data": response.model_dump()}
    except ValidationError as e:
        log.warning(f"Web validation failed: {e}")
        raise HTTPException(status_code=422, detail=e.errors())
    except TradingBotException as e:
        log.error(f"Web order failed: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        log.error(f"Unexpected web error: {e}")
        raise HTTPException(status_code=500, detail="An unexpected error occurred.")

if __name__ == "__main__":
    uvicorn.run("web:app", host="127.0.0.1", port=8000, reload=True)
