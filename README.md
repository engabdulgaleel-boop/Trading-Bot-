# AI Arbitrage Trading Platform — Phase 0

Documentation-only architecture baseline. No application code, migrations, Docker services, exchange credentials, or live-trading capability are included in Phase 0.

## Safety posture
- Default future mode: `PAPER`.
- AI is advisory-only; deterministic Risk Engine, Kill Switch, and Execution Safety Controls have final authority.
- Live trading is prohibited until all roadmap gates pass and an explicit human approval is recorded.

## Documents
- `MASTER_PROJECT_INDEX.md` — document map and requirements traceability.
- `PROJECT_CHANGELOG.md` — Phase 0 change record.
- `architecture/PHASE0_SYSTEM_ARCHITECTURE.md` — complete A–J architecture.
- `architecture/AI_GOVERNANCE.md` — agent contracts, permissions, and failure behavior.
- `architecture/SECURITY_AND_RISK.md` — threat model, controls, limits, and kill switch.
- `docs/ROADMAP_AND_ACCEPTANCE.md` — Phase 0–16 roadmap and measurable gates.
- `docs/DATA_AND_EVENT_CONTRACTS.md` — canonical event and decision schemas.
- `.env.example` — placeholder configuration names only.

## External references
Binance WebSocket stream names and payload fields: https://developers.binance.com/docs/binance-spot-api-docs/web-socket-streams
Binance trading filters: https://developers.binance.com/docs/binance-spot-api-docs/filters
