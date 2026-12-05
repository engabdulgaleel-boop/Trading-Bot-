# Master Project Index — Phase 1

## Project Status
```text
Project Status: PHASE 9 COMPLETED
Current Phase: PHASE 9
Next Phase: PHASE 10 (not authorized; awaiting explicit approval)
Live Trading: DISABLED
Trading Mode: PAPER
```

## Scope
Phase 1 delivered the infrastructure baseline: Docker Compose stack definition, PostgreSQL schema (19 tables, repeatable migration), Redis hot-state configuration, backend healthcheck enforcing PAPER-safe fail-closed behavior, and 7 integration tests. No Phase 2 market-data, strategy, or AI code exists.

## Traceability
| Requirement | Primary document/artifact |
|---|---|
| Phase 0 architecture | `architecture/PHASE0_SYSTEM_ARCHITECTURE.md` |
| AI governance | `architecture/AI_GOVERNANCE.md` |
| Security & risk | `architecture/SECURITY_AND_RISK.md` |
| Phase 0 risk assessment | `architecture/PHASE0_RISK_ASSESSMENT.md` |
| Technology comparison | `docs/TECHNOLOGY_COMPARISON.md` |
| Data/event contracts | `docs/DATA_AND_EVENT_CONTRACTS.md` |
| Roadmap & gates | `docs/ROADMAP_AND_ACCEPTANCE.md` |
| Compose stack | `docker-compose.yml` |
| DB schema migration | `deployment/docker/postgres/init/001_schema.sql` |
| Redis config | `deployment/docker/redis/redis.conf` |
| Infra healthcheck | `backend/app/core/healthcheck.py` |
| Integration tests | `tests/integration/test_phase1_infrastructure.py` |
| Verification script | `scripts/verify_phase1.sh` |

## Phase status
- Phase 0: COMPLETED (immutable tag `PHASE-0-COMPLETE`).
- Phase 1: COMPLETED (tag `PHASE-1-COMPLETE`); awaiting explicit approval before Phase 2.

## Phase 1 results
- PostgreSQL 16: migration `001_schema` applied twice (repeatable); 19 tables present; healthcheck latency ~5.9 ms.
- Redis 7: PING OK; hot-state roundtrip and atomic lock (SET NX) verified; latency ~1.7 ms.
- Docker Compose: full stack authored (postgres/redis/backend, healthchecks, volumes, network); statically validated (YAML parse, service graph). Docker daemon unavailable in this environment — live `docker compose up` verification must run on a Docker-capable host via `scripts/verify_phase1.sh`.
- Tests: 7/7 integration tests passed.
- Safety: `TRADING_MODE=LIVE` correctly rejected by healthcheck (fail-closed); default is PAPER.

## Known limitations
- Docker CLI/daemon absent in this sandbox: compose validated statically; runtime compose verification deferred to a Docker-capable host.
- No market-data, strategy, execution, or AI code yet (Phase 2+).
- Dev credentials in compose defaults are local-only placeholders; production must use the secrets model in `architecture/SECURITY_AND_RISK.md`.

## Checkpoints
- `PHASE-0-COMPLETE` (immutable) — `/trading-bot/snapshots/PHASE-0-COMPLETE`
- `PHASE-1-COMPLETE` — `/trading-bot/snapshots/PHASE-1-COMPLETE`

## Phase 1 Final Gate (2026-08-28)
- Persistence verified; `PHASE-0-COMPLETE` and `PHASE-1-COMPLETE` intact.
- Schema audit: PASS, 4 non-critical observations documented (see `docs/PHASE1_FINAL_GATE.md`).
- Redis design review: PASS (TTLs, key conventions, memory/persistence/recovery defined).
- Docker runtime verification: procedure authored (`docs/PHASE1_DOCKER_RUNTIME_VERIFICATION.md`); NOT executed (no daemon).
- Phase 2 readiness: PASS against current official Binance docs.

## Phase 2 — Batch 1: Binance Connectivity (2026-08-28)
- `backend/app/config/settings.py` — BinanceSettings (env, wss enforcement, official limits), TradingModeGuard (LIVE rejected).
- `backend/app/exchanges/interface.py` — MarketDataExchangeInterface; trading methods raise NotImplementedError; AsyncQueueMetrics.
- `backend/app/exchanges/binance/adapter.py` — asyncio WS connection manager: lifecycle, backoff reconnect, silence watchdog, 24h rollover, bounded queue backpressure, structured events, metrics.
- `backend/app/market_data/models.py` — RawStreamEvent/ConnectionEvent/ConnectionState/StreamKind.
- `backend/app/core/logging.py` — structured JSON logs with secret redaction.
- Tests: 16 Batch 1 tests (config, lifecycle, timeout, reconnect, malformed, heartbeat, cancellation, backpressure) + 7 Phase 1 = 23 passed.
- Real Binance connectivity: NOT possible in this sandbox (HTTP 451 geo-block); runnable script `scripts/test_binance_connectivity.py`.
- Docs: `docs/PHASE2_BINANCE_CONNECTIVITY.md`.
- PAPER default; LIVE disabled; no order-book sync / arbitrage / AI / execution.

## Phase 2 — Batch 2: Order-Book Sync (2026-08-28)
- Added deterministic Binance snapshot + buffered diff-depth synchronization (`U/u`, gap detection, resync, stale blocking), per-symbol isolation, metrics, 12 tests, docs, and real-host verification script. No trading/arbitrage/AI code.

## Phase 2 — Batch 2 Remediation (2026-08-28)
- H1 fixed: `snapshot_attempts` now performs genuine bounded snapshot retry (fresh fetch per attempt, backoff, fail-closed FAILED on exhaustion).
- H2 fixed: gaps trigger automatic self-driving resync (fresh snapshot + buffered deltas) via a single guarded `_auto_resync` task; budget-bounded; consumer blocked until SYNCED.
- M1 fixed: `is_stale()`/`is_crossed()`/`usable_snapshot()` are pure reads; explicit idempotent `mark_stale()` is the single transition point; no metric inflation on reads.
- Added tests: snapshot retry success/exhaustion, automatic gap→resync→SYNCED, resync budget exhaustion, consumer blocked during recovery, pure-read/no-oscillation, crossed-book block, malformed flood, high-rate updates, repeated resync, multi-symbol isolation.

## Phase 2 — Batch 3: Market Data Engine (2026-08-28)
- `market_data/state.py` — Phase 0 market-state normalization (Decimal, INVALID/zero/negative rejection).
- `market_data/state_store.py` — Redis hot state with TTLs (price 30s, book meta 60s, market state 15s) + sampled PostgreSQL persistence (every-Nth tick, system_events) via to_thread.
- `market_data/engine.py` — MarketDataEngine wiring adapter (bookTicker+depth) → per-symbol synchronizers → normalization → Redis/PG; initial sync driver, stale watchdog via mark_stale(), cancellation-safe close.
- `exchanges/binance/adapter.py` — backward-compatible `stream_suffixes` option.
- Tests: Batch 3 suite added; full suite green. PAPER enforced; LIVE rejected; no forbidden scope.

- Batch 3 verification fixes: classifier ordering, JSONB casts, engine sync accounting, graceful shutdown; full suite green.

## Phase 3 — Multi-Market Scanner (2026-08-30)
- `scanner/candidates.py` — Decimal-only spread bps, imbalance %, liquidity tier, candidate model with expiry; fail-closed evaluation.
- `scanner/scanner.py` — MultiMarketScanner: per-symbol concurrent evaluation via usable_snapshot(); freshness SLO p50/p95; Redis TTL-capped candidates; sampled PG observations; LIVE rejected.
- `state_store.py` — additive publish_candidate() helper (TTL ≤15s).
- Tests: 24 Phase 3 tests (spread/imbalance/liquidity/freshness/TTL/expiry/fail-closed/Decimal/isolation/10-symbol concurrency/50-symbol load/no-head-of-line-blocking/LIVE rejection). Full suite green.
- Real Binance soak remains environment-blocked (HTTP 451); Docker runtime not run (no daemon).

## Phase 4 — Opportunity Engine (2026-08-30)
- `opportunity/models.py` — Opportunity/OpportunityRejection (Decimal, evidence, expiry, canonical replay).
- `opportunity/costs.py` — versioned deterministic cost model (fees/slippage/execution/net-edge/expected profit), Decimal-only.
- `opportunity/engine.py` — fail-closed candidate→opportunity pipeline; net_edge>0 required; ZERO/NEGATIVE_NET_EDGE rejections; deterministic score.
- Golden fixtures + replay tests; Phase 3 regression green; full suite green.
- docs/PHASE5_ARBITRAGE_STRATEGIES.md — Phase 5 arbitrage strategies (snapshot barrier, routes, filters, economics, determinism)
- backend/app/strategies/ — strategy evaluation layer (analytical only)
- docs/PHASE6_AI_LAYER.md — Phase 6 AI governance layer (advisory agents, provider abstraction, fail-closed)
- backend/app/agents/ — AI governance agents (advisory only; 3 implemented + 5 deferred stubs)
- docs/PHASE7_PAPER_TRADING.md — Phase 7 paper trading (simulated fills, fail-closed gates, deterministic chain)
- backend/app/paper/ — paper trading simulator (no exchange access)
- docs/PHASE8_BACKTESTING.md — Phase 8A backtesting (synthetic replay, leakage gates, canonical report)
- backend/app/backtest/ — deterministic replay layer (offline, no exchange access)

## Phase 9 — Risk Management & Kill Switch (2026-09-18)
- `backend/app/risk/models.py` — RiskConfig/RiskCheckRequest/RiskDecision/KillSwitchState/RiskReason (Decimal-only, no I/O, single-account scope by design).
- `backend/app/risk/engine.py` — deterministic RiskEngine.evaluate(); fail-closed; every RiskReason exhaustively partitioned into critical (kill-switch-worthy) vs action-only.
- `backend/app/risk/killswitch.py` — two-state (ARMED/HALTED) machine; atomic PostgreSQL-advisory-lock compare-and-set; manual HALT and operator recovery both reject AI-shaped identities.
- `backend/app/risk/persistence.py` — RiskPersistence over the EXISTING `risk_events`/`system_events` tables (no schema change); PostgreSQL authoritative, Redis best-effort cache only (30s TTL).
- `backend/app/risk/audit.py` — structured audit events (log + system_events/risk_events rows).
- `backend/app/risk/execution_gate.py` — ExecutionGate: additive adapter enforcing all 5 AND-conditions (Supervisor ACCEPT, Risk ACCEPT, Kill Switch ARMED, paper-safe mode, fresh snapshot) before calling the FROZEN `PaperTradingEngine.execute()`; never modifies Phase 7.
- `backend/app/risk/latency.py` — wall-clock latency harness for the risk→kill-switch→gate pipeline.
- `docs/PHASE9_RISK_MANAGEMENT.md` — architecture, kill-switch state machine, fail-closed matrix, persistence model, AI boundary, concurrency semantics, latency measurement, close-out findings, known limitations.
- Tests: 64 Phase 9 tests (test_phase9_risk_engine.py, test_phase9_killswitch.py, test_phase9_execution_gate.py) + shared chain helpers (tests/unit/phase9_chain.py). Full repository regression: 266/266 passed (202 Phase 0-8A + 64 Phase 9), 0 failures, 0 unexpected skips. Phase 8A frozen hashes (dataset_hash, report_hash, journal_hash) re-verified byte-identical.
- Close-out fixes (additive-only, inside execution_gate.py): (1) malformed risk_request now triggers the kill switch identically to an in-engine RiskEngineError (originally reported failing test, now passing); (2) forged/malformed AI `supervisor` object now rejected by an isinstance(SupervisorOutput) guard before `.decision` is trusted, closing a fail-open gap that previously reached the frozen paper engine and crashed with an unhandled AttributeError.
- Latency: 100-request batch, p95 12.05 ms, max 55.81 ms, target <=250 ms PASS (test-harness measurement, not a production claim).
- No new tables/schema migration. Advisory AI (Phase 6) has no authority over the kill switch or execution; Supervisor ACCEPT is necessary but never sufficient. LIVE trading remains permanently disabled via the existing TradingModeGuard. Known limitation: a residual execution race window remains (only the LAST kill-switch check before calling the frozen paper engine is authoritative) — documented, not eliminated, out of scope for an additive adapter.
- Phase 0-8A checkpoints and frozen files (paper/backtest/strategies/opportunity/market_data/agents/config/exchanges, schema) confirmed unmodified via git diff HEAD.
- Next: Phase 10 — NOT authorized; awaiting explicit approval.

## Phase 11 progress — index catch-up (2026-10-16)
- 11A observability (d3555ca): metrics/health/trace-logging, observation-only, 33/33 focused tests (two environments, documented deviations).
- 11B secret management & security hardening (5f6a9a2): .gitignore, secrets layer, redaction keys, RCD allowlist; 16 tests; independent review with findings.
- 11C core redaction unification (f4db8e2): REDACT_KEYS single source of truth (23 keys); 6 mutation-verified tests.
- 11D dashboard foundation (this batch, SHA pending): read-only RBAC (viewer/operator/admin) + closed-schema state aggregation; 40 tests.
- Suite status: focused suites green (89 passed / 3 by-design skips, sandbox py3.11); owner full-unit run 600 passed / 234 environmental failures (py3.14; docker-compose services needed for a fully green run — documented).
- O1 test_15e structural failure and O2 tracked-.pyc noise remain open (governance/hygiene decisions pending); O3 python3.12 full-suite re-run outstanding (owner-side).
