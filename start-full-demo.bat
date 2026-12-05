@echo off
REM Trading Bot — FULL LIVE DEMO (server + publisher + browser)
cd /d C:\Users\abdul\trading-bot\trading-bot-final
title Trading Bot LIVE Demo
set PYTHONPATH=backend;tests/unit
echo ============================================
echo  Trading Bot - LIVE demo (server + publisher)
echo ============================================
start "" http://127.0.0.1:8000/dashboard
start "publisher" cmd /k "cd /d C:\Users\abdul\trading-bot\trading-bot-final && set PYTHONPATH=backend;tests/unit && C:\Users\abdul\venvs\tb-312\Scripts\python.exe -c "import sys; sys.path.insert(0,'backend'); from app.dashboard.demo_publisher import DemoPublisher, binance_public_ticker; import redis; r=redis.Redis(host='127.0.0.1',port=6379); DemoPublisher(r,['BTCUSDT','ETHUSDT','SOLUSDT'],mode='live',rest_getter=binance_public_ticker).run()""
for /f "delims=" %%t in ('C:\Users\abdul\venvs\tb-312\Scripts\python.exe -c "import sys; sys.path.insert(0,'backend'); from app.api.auth import issue_token; print(issue_token('demo-11e-secret','admin',ttl_seconds=43200))"') do set TOKEN=%%t
echo  Token: %TOKEN%
echo  (paste into the dashboard header field)
echo ============================================
C:\Users\abdul\venvs\tb-312\Scripts\python.exe -c "import sys; sys.path.insert(0,'backend'); sys.path.insert(0,'tests/unit'); from fastapi import FastAPI; from app.api.routes_system import build_system_router; from app.api.routes_panels import build_panels_router; from app.api.routes_web import build_web_router; from app.dashboard.adapters import OpportunitiesReader, MarketsReader, RiskPanelReader, AiPanelReader; import redis, time; rc=redis.Redis(host='127.0.0.1',port=6379); secret='demo-11e-secret'; app=FastAPI(title='Trading Bot Dashboard'); app.include_router(build_system_router(secret)); app.include_router(build_panels_router(secret, opportunities=OpportunitiesReader(rc,now_ms=lambda:int(time.time()*1000)), markets=MarketsReader(rc,['BTCUSDT','ETHUSDT','SOLUSDT'],now_ms=lambda:int(time.time()*1000)), risk=RiskPanelReader(lambda:{'state':'ARMED'}), ai=AiPanelReader(lambda:True, lambda:{'histograms':{}}))); app.include_router(build_web_router()); import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8000)"
pause
