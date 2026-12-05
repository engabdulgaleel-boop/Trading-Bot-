"""Trading Bot - ONE-CLICK OPERATIONS CENTER (FINAL).
Double-click: starts price feed + API server (system+panels+ops+web) + browser.
Page auto-connects. Press START PAPER SESSION. Localhost demo, paper-only."""
import sys, os, time, threading, webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "backend"))
sys.path.insert(0, os.path.join(ROOT, "tests", "unit"))

SECRET = "demo-11e-secret"
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]


def redis_client():
    try:
        import redis
        r = redis.Redis(host="127.0.0.1", port=6379, socket_connect_timeout=1.0)
        r.ping()
        return r
    except Exception:
        return None


def build_app(rc):
    from fastapi import FastAPI
    from app.api.routes_system import build_system_router
    from app.api.routes_panels import build_panels_router
    from app.api.routes_ops import build_ops_router
    from app.api.routes_web import build_web_router
    from app.dashboard.adapters import OpportunitiesReader, MarketsReader, RiskPanelReader, AiPanelReader
    from app.ops import state as ops_state
    from app.ops.feed import PriceFeed
    now_ms = lambda: int(time.time() * 1000)
    feed_src = PriceFeed(SYMBOLS, mode="live")
    from app.dashboard.demo_publisher import binance_public_ticker
    feed_src._rest = binance_public_ticker
    app = FastAPI(title="Trading Bot Operations Center")
    app.include_router(build_system_router(SECRET))
    app.include_router(build_panels_router(
        SECRET,
        opportunities=OpportunitiesReader(feed_src, now_ms=now_ms),
        markets=MarketsReader(feed_src, SYMBOLS, now_ms=now_ms),
        risk=RiskPanelReader(lambda: {"state": "ARMED"}),
        ai=AiPanelReader(lambda: True, lambda: {"histograms": {}})))
    ops_state._STATE = None
    app.include_router(build_ops_router(SECRET, redis_available=lambda: ((True, "ok") if rc else (False, "not reachable - simulated feed active")), redis_client=rc))
    app.include_router(build_web_router())
    return app


def main():
    print("=" * 54)
    print("  TRADING BOT - OPERATIONS CENTER (starting...)")
    print("=" * 54)
    rc = redis_client()
    print("  redis:", "CONNECTED (live prices path)" if rc else "not available - simulated feed (honest labeling)")
    from app.api.auth import issue_token
    token = "Bearer " + issue_token(SECRET, "admin", ttl_seconds=43200)
    print("\n  TOKEN (12h): " + token)
    print("\n  Browser opens in 3 seconds. Page auto-connects.")
    print("  Then press: START PAPER SESSION\n")
    time.sleep(3)
    webbrowser.open("http://127.0.0.1:8000/dashboard")
    import uvicorn
    uvicorn.run(build_app(rc), host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
