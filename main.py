from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from stock_service import get_stock_data, get_stock_info, AVAILABLE_STOCKS

app = FastAPI(title="Stock Market Dashboard")

# app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "stocks": AVAILABLE_STOCKS
    })


@app.get("/api/stock/{symbol}")
async def stock_data(symbol: str, period: str = "1mo"):
    data = get_stock_data(symbol.upper(), period)
    return data


@app.get("/api/stock/{symbol}/info")
async def stock_info(symbol: str):
    info = get_stock_info(symbol.upper())
    return info


@app.get("/api/compare")
async def compare_stocks(symbols: str = "AAPL,GOOGL", period: str = "1mo"):
    symbol_list = [s.strip().upper() for s in symbols.split(",")]
    results = {}
    for sym in symbol_list:
        results[sym] = get_stock_data(sym, period)
    return results
