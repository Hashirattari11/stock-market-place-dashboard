import yfinance as yf
from datetime import datetime

AVAILABLE_STOCKS = [
    {"symbol": "AAPL",  "name": "Apple Inc."},
    {"symbol": "GOOGL", "name": "Alphabet Inc."},
    {"symbol": "MSFT",  "name": "Microsoft Corp."},
    {"symbol": "AMZN",  "name": "Amazon.com Inc."},
    {"symbol": "TSLA",  "name": "Tesla Inc."},
    {"symbol": "META",  "name": "Meta Platforms"},
    {"symbol": "NVDA",  "name": "NVIDIA Corp."},
    {"symbol": "NFLX",  "name": "Netflix Inc."},
]

PERIOD_MAP = {
    "1wk": "5d",
    "1mo": "1mo",
    "3mo": "3mo",
    "6mo": "6mo",
    "1y":  "1y",
}


def get_stock_data(symbol: str, period: str = "1mo") -> dict:
    try:
        yf_period = PERIOD_MAP.get(period, "1mo")
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=yf_period)

        if hist.empty:
            return {"error": f"No data found for {symbol}"}

        dates  = hist.index.strftime("%Y-%m-%d").tolist()
        closes = [round(float(v), 2) for v in hist["Close"].tolist()]
        opens  = [round(float(v), 2) for v in hist["Open"].tolist()]
        highs  = [round(float(v), 2) for v in hist["High"].tolist()]
        lows   = [round(float(v), 2) for v in hist["Low"].tolist()]
        vols   = [int(v) for v in hist["Volume"].tolist()]

        current  = closes[-1]
        previous = closes[-2] if len(closes) > 1 else closes[-1]
        change   = round(current - previous, 2)
        change_p = round((change / previous) * 100, 2) if previous else 0

        return {
            "symbol":    symbol,
            "dates":     dates,
            "closes":    closes,
            "opens":     opens,
            "highs":     highs,
            "lows":      lows,
            "volumes":   vols,
            "current":   current,
            "change":    change,
            "change_pct": change_p,
            "high_52w":  round(max(closes), 2),
            "low_52w":   round(min(closes), 2),
        }
    except Exception as e:
        return {"error": str(e)}


def get_stock_info(symbol: str) -> dict:
    try:
        ticker = yf.Ticker(symbol)
        info   = ticker.info
        return {
            "symbol":      symbol,
            "name":        info.get("longName", symbol),
            "sector":      info.get("sector", "N/A"),
            "industry":    info.get("industry", "N/A"),
            "market_cap":  info.get("marketCap", 0),
            "pe_ratio":    info.get("trailingPE", 0),
            "dividend":    info.get("dividendYield", 0),
            "description": info.get("longBusinessSummary", "")[:300] + "..." if info.get("longBusinessSummary") else "N/A",
        }
    except Exception as e:
        return {"error": str(e)}
