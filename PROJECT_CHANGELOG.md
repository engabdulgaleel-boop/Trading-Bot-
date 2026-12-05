# Project Changelog

## 2026-08-19 — Phase 0 — Completed and Persisted

### Work completed
- Defined production-oriented layered architecture.
- Defined eight AI agents plus Supervisor and explicit advisory-only permissions.
- Defined deterministic risk gate, Kill Switch, paper-first mode, and live-trading prohibition.
- Defined event contracts, security model, default safety limits, roadmap, and measurable phase gates.
- Added documentation and placeholder environment configuration only.

### Files created
- `README.md`
- `.env.example`
- `MASTER_PROJECT_INDEX.md`
- `PROJECT_CHANGELOG.md`
- `architecture/PHASE0_SYSTEM_ARCHITECTURE.md`
- `architecture/AI_GOVERNANCE.md`
- `architecture/SECURITY_AND_RISK.md`
- `docs/DATA_AND_EVENT_CONTRACTS.md`
- `docs/ROADMAP_AND_ACCEPTANCE.md`

### Files modified
- `MASTER_PROJECT_INDEX.md` — added exact project status, architecture summary, technology stack, agents, security model, and known limitations.
- `PROJECT_CHANGELOG.md` — recorded persistence checkpoint and Phase 0 completion state.

### Architecture decisions
- Event-driven asynchronous boundaries for market monitoring.
- Redis for hot state; PostgreSQL for durable records and audit.
- AI advisory-only with an allow-listed read-only tool gateway.
- Paper trading as the default mode.
- Deterministic, fail-closed Risk Engine and Kill Switch as final authority.
- Exchange adapter abstraction for future multi-exchange support.
- Immutable decision and execution audit chain.

### Tests and validation
- File inventory and line-count verification completed.
- Required documentation files verified in the project tree.
- No Phase 1+ implementation files, Docker services, migrations, API keys, or live execution code present.
- Placeholder environment configuration contains no real credentials.
- Git checkpoint created and tagged `PHASE-0-COMPLETE`.

### Known issues and limitations
- No Phase 1+ implementation exists.
- No Docker services, database, Redis instance, Binance connection, live credentials, live execution, or profitability claim exists.
- Runtime latency and strategy performance remain to be measured later.
- AI Drive persistence is represented by the snapshot folder and uploaded artifacts; the sandbox Git tag is a separate local checkpoint.

### Next phase
Phase 1 — Docker, PostgreSQL, and Redis — only after explicit user approval.

No Phase 1 work has started.

## 2026-08-19 — Phase 0 Supplemental Deliverables — Completed

### Work completed
- Created the full Phase 0 system architecture infographic from the persisted architecture baseline.
- Created a detailed Phase 0 risk assessment covering AI boundaries, AI failures, Kill Switch failures, market data, execution, position synchronization, API failures, worst-case financial scenarios, capital protection, and human override.
- Created a technology comparison report covering selected technologies, alternatives, advantages, disadvantages, and selection rationale.

### Files created
- `architecture/PHASE0_SYSTEM_ARCHITECTURE_INFOGRAPHIC.svg`
- `architecture/PHASE0_SYSTEM_ARCHITECTURE_INFOGRAPHIC.png`
- `architecture/PHASE0_RISK_ASSESSMENT.md`
- `docs/TECHNOLOGY_COMPARISON.md`

### Files modified
- `MASTER_PROJECT_INDEX.md` — appended supplemental deliverables and checkpoint-preservation note.
- `PROJECT_CHANGELOG.md` — appended this supplemental Phase 0 entry.

### Validation
- Existing Phase 0 architecture, AI governance, event-contract, and roadmap files were inspected before deriving the new deliverables.
- Architecture infographic labels were derived from the baseline architecture.
- SVG was converted to PNG and both formats were verified as files.
- The immutable `PHASE-0-COMPLETE` checkpoint was not edited.
- No Phase 1 implementation, infrastructure, exchange connection, or live-trading work started.

### Next phase
Wait for the explicit command: `START PHASE 1`.

## 2026-08-22 — Phase 1 — Infrastructure — Completed

### Work completed
- Authored Docker Compose stack: PostgreSQL 16, Redis 7, backend healthcheck service, healthchecks, named volumes, isolated network, 127.0.0.1-bound ports.
- Wrote repeatable schema migration `001_schema.sql` covering all Phase 0 tables (markets, ticks, order books, opportunities, strategies, orders, fills, positions, balances, trades, risk/system events, daily statistics, backtest runs, AI decisions/events/recommendations, agent performance) with NUMERIC financial columns and CHECK constraints.
- Wrote Redis config (AOF persistence, bounded memory, LRU eviction) for hot state only.
- Implemented `backend/app/core/healthcheck.py`: PAPER-default mode validation, fail-closed LIVE rejection, PG/Redis connectivity checks.
- Authored 7 integration tests and `scripts/verify_phase1.sh`.

### Files created
- `docker-compose.yml`
- `deployment/docker/postgres/init/001_schema.sql`
- `deployment/docker/redis/redis.conf`
- `backend/app/core/healthcheck.py`, `backend/requirements.txt`, package `__init__.py` files
- `tests/integration/test_phase1_infrastructure.py`
- `scripts/verify_phase1.sh`

### Files modified
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md` — Phase 1 status/results.

### Tests and validation
- Migration applied twice — repeatable, no errors.
- PostgreSQL health: 19 tables, 5.9 ms latency.
- Redis health: PONG, 1.7 ms; hot-state hash roundtrip and SET NX atomic lock verified.
- Integration tests: 7 passed, 0 failed (0.12 s).
- Fail-closed check: `TRADING_MODE=LIVE` rejected.
- Compose: static YAML/service-graph validation passed; live daemon verification deferred (no Docker daemon in this environment).

### Known issues and limitations
- Docker daemon unavailable in sandbox; `docker compose up` must be run on a Docker-capable host.
- Dev-only placeholder credentials; no real secrets present.
- No Phase 2+ code exists.

### Next phase
Phase 2 — Binance Market Data — only after explicit approval.

## 2026-08-28 — Phase 1 Final Gate — Audit

### Work completed
- Verified Phase 1 persistence and both checkpoints (unchanged).
- Audited all 19 tables vs Phase 0 contracts: PASS; 4 non-critical observations documented (audit correlation fields as JSONB, market_ticks symbol FK, partitioning, agent_performance DATERANGE).
- Reviewed Redis design for all six hot-state uses; defined TTLs, key naming, stale handling, memory, persistence, recovery.
- Authored Docker runtime verification procedure (not executed).
- Phase 2 readiness review against current official Binance docs (streams, limits, keepalive, order-book sync procedure).

### Files created
- `docs/PHASE1_DOCKER_RUNTIME_VERIFICATION.md`
- `docs/PHASE1_FINAL_GATE.md`

### Files modified
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md` — gate record appended.

### Constraints honored
- No Phase 2 WebSocket/exchange/market-data/strategy/AI/trading code created.
- Neither checkpoint modified.

### Next phase
Phase 2 — Binance Market Data — only after explicit approval.

## 2026-08-28 — Phase 2 Batch 1 — Binance Connectivity Foundation

### Work completed
- Binance configuration (pydantic-settings, env-driven, wss enforcement, official stream/connection/rate limits).
- Exchange interface (market-data only; trading methods unimplemented) + connection metrics.
- Binance market-data adapter: connection lifecycle, exponential-backoff reconnect with budget, silence heartbeat watchdog, 24h TTL rollover, bounded-queue backpressure, malformed-message handling, graceful cancellation-safe shutdown, structured JSON logging with secret redaction.
- Real-connectivity script for unrestricted hosts.

### Files created
- `backend/app/config/settings.py`, `backend/app/core/logging.py`
- `backend/app/market_data/models.py`, `backend/app/exchanges/interface.py`, `backend/app/exchanges/binance/adapter.py`
- `tests/unit/test_phase2_batch1_connectivity.py` (16 tests)
- `scripts/test_binance_connectivity.py`
- `docs/PHASE2_BINANCE_CONNECTIVITY.md`

### Files modified
- `backend/requirements.txt` (+pydantic-settings, pytest-asyncio)
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md`

### Tests
- 23 passed, 0 failed (16 new Batch 1 + 7 Phase 1 integration).

### Known issues
- Real Binance WS/REST unreachable from this sandbox (HTTP 451 geo-block); connectivity must be verified on an unrestricted host.
- Order-book synchronization intentionally deferred to Batch 2.

### Next batch
Batch 2 — order-book synchronization (snapshot + diff-depth U/u) — only after approval.

## 2026-08-28 — Phase 2 Batch 2 — Order-Book Synchronization

### Work completed
- Implemented official Binance snapshot + buffered diff-depth synchronization.
- Added deterministic in-memory Decimal order book, per-symbol isolation, stale blocking, gap detection/resync, bounded buffers, and metrics.
- Added deterministic fake REST/WS tests and a real-host verification script.

### Files created
- `backend/app/market_data/orderbook.py`
- `tests/unit/test_phase2_batch2_orderbook.py`
- `scripts/verify_binance_orderbook.py`
- `docs/PHASE2_ORDERBOOK_SYNC.md`

### Files modified
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md`

### Constraints honored
- No arbitrage, strategy, profitability, order creation/cancellation, execution, AI decisions, portfolio, or live trading.
- `create_order()` remains unimplemented. PAPER default and LIVE rejection unchanged.

### Next batch
Batch 3 — market-data persistence/state publication — only after explicit approval.

## 2026-08-28 — Phase 2 Batch 2 — Remediation (H1/H2/M1)

### Work completed
- H1 root cause: snapshot retry loop never iterated; fixed with genuine bounded retry and FAILED terminal state.
- H2 root cause: gap reset state but did not self-drive resync; fixed with guarded `_auto_resync` task (bounded, race-safe, cancellation-safe).
- M1 root cause: read methods mutated state/metrics; fixed by pure reads + explicit idempotent `mark_stale()`.
- Rewrote `backend/app/market_data/orderbook.py`; rewrote/extended `tests/unit/test_phase2_batch2_orderbook.py` (now 22 tests).

### Tests
- Full suite: all pass (see report). No real-network claim; sandbox Binance egress is HTTP 451.

### Constraints honored
- No trading/arbitrage/AI/execution/credentials/LIVE. Checkpoints unchanged.

## 2026-08-28 — Phase 2 Batch 3 — Market Data Engine

### Work completed
- Event normalization to Phase 0 market-state contract (state.py).
- Redis hot-state publication with TTLs; sampled PostgreSQL persistence (state_store.py).
- Market Data Engine: adapter+synchronizer wiring, initial-sync driver, reconnect→auto-resync path, stale watchdog, snapshot metrics (engine.py).
- Adapter: backward-compatible stream_suffixes option for depth streams.

### Files created
- `backend/app/market_data/state.py`, `state_store.py`, `engine.py`
- `tests/unit/test_phase2_batch3_engine.py`
- `docs/PHASE2_MARKET_DATA_ENGINE.md`

### Files modified
- `backend/app/exchanges/binance/adapter.py` (stream_suffixes)
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md`

### Constraints honored
- PAPER default, LIVE rejected, trading methods unimplemented; Decimal preserved; per-symbol isolation; bounded queues/buffers; no arbitrage/strategy/AI/execution/credentials; checkpoints untouched.
- Real Binance connectivity NOT VERIFIED (HTTP 451). Docker runtime NOT VERIFIED (no daemon).

### Next
Awaiting explicit authorization; no further batches self-started.

### Batch 3 remediation note (2026-08-28)
Fixed three defects found during Batch 3 verification: (1) stream classifier matched `@ticker` inside `bookTicker` before the longer suffix — reordered so `bookTicker` wins; (2) psycopg3 JSONB casts added for `raw`/`context` columns; (3) engine `books_synced` accounting moved into the sync-task callback and tests use graceful `close()` shutdown instead of mid-generator cancellation; NUMERIC(38,18) round-trip compared as Decimal. Final full suite: all tests pass.

## 2026-08-30 — Phase 3 — Multi-Market Scanner

### Work completed
- Candidate model + measurable detection: spread expansion, order-book imbalance, liquidity tiering, freshness (Decimal-only).
- MultiMarketScanner with per-symbol isolation, fail-closed usable-book gate, candidate expiry, Redis TTL-capped publication, sampled PG observations, freshness p50/p95.
- Additive publish_candidate() in state_store.

### Files created
- `backend/app/scanner/__init__.py`, `candidates.py`, `scanner.py`
- `tests/unit/test_phase3_scanner.py` (24 tests)
- `docs/PHASE3_SCANNER.md`

### Files modified
- `backend/app/market_data/state_store.py` (additive helper only)
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md`

### Constraints honored
- No arbitrage/profitability/fees/slippage/net-edge/strategy/AI/execution/portfolio/credentials. PAPER default; LIVE rejected. Batch 2 H1/H2/M1 untouched. Phase 0/1/2 checkpoints untouched.

### Next
Phase 4 (Opportunity Engine) — NOT authorized; awaiting explicit approval.

## 2026-08-30 — Phase 4 — Opportunity Engine

### Work completed
- Deterministic cost model (versioned constants; Decimal-only fee/slippage/execution/net-edge/expected-profit).
- OpportunityEngine: fail-closed pipeline; strict net_edge>0 emission; ZERO/NEGATIVE_NET_EDGE + six other precise rejection codes; deterministic factors and score; candidate-expiry inheritance.
- Golden fixtures and byte-identical canonical replay tests.
- Verification self-caught and fixed: engine slippage unified to costs.slippage_cost (single source of truth); golden fixture arithmetic corrected after independent in-repo assertion (case1 slip=20.5/net=7.5/profit=0.01875; case3 net exactly 0).

### Files created
- `backend/app/opportunity/__init__.py`, `models.py`, `costs.py`, `engine.py`
- `tests/unit/test_phase4_opportunity.py`
- `tests/fixtures/opportunity_golden.json`
- `docs/PHASE4_OPPORTUNITY_ENGINE.md`

### Files modified
- `MASTER_PROJECT_INDEX.md`, `PROJECT_CHANGELOG.md`

### Constraints honored
- No execution/routing/portfolio/AI/credentials/backtesting/Phase 5 scope. PAPER default; LIVE rejected; execution stubs unimplemented. Phase 0/1/2/3 checkpoints untouched.

### Next
Phase 5 (Arbitrage Strategies) — NOT authorized; awaiting explicit approval.

### Phase 4 verification note (2026-08-30)
Two test-authoring defects found and fixed during Phase 4 verification (implementation unchanged): (1) expiring-candidate test kept the book fresh at the evaluation instant; (2) canonical replay assertions derive expected serialized strings from the pinned fixture via the cost functions (scale-safe) rather than hardcoded Decimal scales. Final full suite green.

## Phase 5 — Arbitrage Strategies (2026-08-30)
- Added backend/app/strategies/: snapshot.py (AtomicMarketSnapshot fail-closed barrier, max-skew policy), models.py (Route/RouteLeg/StrategyEvaluation/StrategyRejection + canonical JSON), filters.py (PRICE_FILTER/LOT_SIZE/MIN_NOTIONAL), economics.py (direction-aware pricing, Decimal-only leg economics), engine.py (cross-market, triangular, temporary mispricing).
- Golden fixtures: tests/fixtures/phase5_cross_market_golden.json, phase5_triangular_golden.json, phase5_mispricing_golden.json (pinned ids/timestamps/config version).
- Tests: tests/unit/test_phase5_strategies.py (31 tests) — snapshot barrier, filters, economics, three strategies, no-look-ahead, negative/zero edge, route isolation, PAPER/LIVE gate, execution-interface integrity, determinism replay.
- No execution, no orders, no AI, no credentials; PAPER default, LIVE rejected. Phase 0-4 semantics untouched.

## Phase 6 — AI Governance Layer (2026-09-02)
- Added backend/app/agents/: models.py (typed outputs, strict schema parsers, canonical JSON, fingerprints), provider.py (vendor-neutral AIProvider + deterministic MockProvider + usage records), base.py (PAPER gate, prompt-injection separation, evidence sanitization), arbitrage.py, risk.py, supervisor.py (deterministic governance policy), deferred.py (5 documented stubs raising NotImplementedError).
- Fixtures: tests/fixtures/phase6_golden.json (10 scenarios). Tests: tests/unit/test_phase6_agents.py — typed outputs, 100% invalid/timeout/conflict/unavailable/malformed safety paths, schema rejection, determinism replay, prompt-injection defense, no-exchanges-import proof, LIVE rejection.
- Advisory only: NO execution path, no credentials, no Phase 7+ functionality. Deterministic Phase 3–5 calculations remain authoritative.

## Phase 7 — Paper Trading (2026-09-11)
- Added backend/app/paper/: models.py (PaperOrderIntent/PaperFill/PaperSession/PaperReject, canonical JSON), simulator.py (direction-aware deterministic leg fills: fees, capped slippage, exec cost, partial fills, virtual latency), engine.py (fail-closed gates + paper ledger, PAPER-only, no app.exchanges).
- Chain helper tests/unit/phase7_chain.py; fixtures tests/fixtures/phase7_paper_golden.json (golden session + 100-scenario chain SHA-256); tests tests/unit/test_phase7_paper.py.
- Roadmap gate met: fees/slippage/partial fills/latency/rejects simulated; 100 repeated deterministic scenarios pass, reproducible. No execution, no credentials, no Phase 8+ scope.

- Phase 7 fix: corrected two test-authoring defects (paper-ledger balance expectation; thin-top-level scenario qty 1->0.1 BTC so request 25 quote exceeds top level and partial fills trigger). Fixture regenerated; chain hash updated; full suite green.

## Phase 8A — Backtesting & Historical Replay (2026-09-13)
- Added backend/app/backtest/: dataset.py (content-addressed synthetic tick contract, SHA-256 dataset hash, fail-closed loader), replay.py (CausalReplayEngine, subject-only evaluation, adapter-only over frozen Phase 5-7), ledger.py (cumulative accounting), metrics.py (17 deterministic metrics), report.py (canonical report + SHA-256).
- tests/unit/phase8_chain.py (scripted 16-tick dataset builder), tests/unit/test_phase8_backtest.py (18 tests incl. leakage gates), tests/fixtures/phase8_backtest_golden.json (pinned report/journal hashes).
- Roadmap gate met: leakage tests pass, metrics report complete, replay reproducible byte-identical from pinned data. Frozen Phase 7 untouched; Phase 7 chain hash unchanged.

- Phase 8A fix: dataset-hash sensitivity test now mutates bid + matching top depth level together (loader top-level consistency validator correctly rejected bid-only mutation). No production-code change. Full suite green.

## Phase 9 — Risk Management & Kill Switch (2026-09-18)
- Added backend/app/risk/: models.py (RiskConfig/RiskCheckRequest/RiskDecision/KillSwitchState/RiskReason, Decimal-only, no I/O), engine.py (deterministic RiskEngine.evaluate, fail-closed, exhaustively-partitioned critical vs action-only reasons), killswitch.py (two-state ARMED/HALTED machine, atomic PostgreSQL-advisory-lock compare-and-set, manual/AI-boundary-enforced recovery), persistence.py (RiskPersistence over the EXISTING risk_events/system_events tables — no schema change — PostgreSQL authoritative, Redis best-effort cache only), audit.py (structured audit events), execution_gate.py (ExecutionGate — additive adapter enforcing all 5 AND-conditions before calling the frozen PaperTradingEngine.execute()), latency.py (virtual-clock-compatible wall-clock latency harness).
- tests/unit/phase9_chain.py (shared deterministic fixtures/factories), tests/unit/test_phase9_risk_engine.py, test_phase9_killswitch.py, test_phase9_execution_gate.py — 64 tests covering every risk-limit boundary, kill-switch transitions/idempotency/concurrency/restart-survival, AI-boundary rejection, and all execution-gate AND-conditions.
- docs/PHASE9_RISK_MANAGEMENT.md — architecture, kill-switch state machine, fail-closed matrix, persistence model, AI boundary, concurrency semantics, latency measurement, known limitations.
- Close-out fixes (both additive-only, inside execution_gate.py): (1) a malformed risk_request reaching the gate's type guard now triggers the kill switch identically to an in-engine RiskEngineError, via one shared synthetic-RiskDecision builder — this was the originally reported failing test, now passing; (2) a forged/malformed AI `supervisor` object (bare `.decision="ACCEPT"` string, no real SupervisorOutput) is now rejected by an explicit isinstance check before `.decision` is trusted, closing a fail-open gap that previously let it reach the frozen paper engine and crash with an unhandled AttributeError.
- Verification: Phase 9 suite 64/64 passed. Full repository regression (Phase 0-8A + Phase 9) 266/266 passed, 0 failures, 0 unexpected skips. Phase 8A frozen hashes re-verified byte-identical (dataset_hash, report_hash, journal_hash all match tests/fixtures/phase8_backtest_golden.json). Latency harness: 100-request batch, p95 12.05 ms, max 55.81 ms, target <=250 ms PASS. No frozen file (paper/backtest/strategies/opportunity/market_data/agents/config/exchanges, schema, Phase 8A golden fixtures) modified — confirmed via git diff HEAD.
- No new tables, no schema migration. Single-account scope only; `scope` is a test/audit correlation tag, not a tenant identifier. LIVE trading remains permanently disabled via the existing TradingModeGuard. Advisory AI (Phase 6) has no authority: Supervisor ACCEPT is necessary but never sufficient; AI-shaped operator identities are rejected outright from kill-switch trigger/recovery.
- Known limitation (documented, not eliminated): a residual execution race window exists because only the kill-switch check immediately before calling the frozen paper engine is authoritative — a HALT landing between "risk ACCEPT" and "call paper.execute()" can still let an already-in-flight call through; closing this fully would require wrapping the gate in the same DB transaction as the kill-switch trigger, out of scope for an additive adapter over a frozen engine.

## Phase 11 — Operational batches (2026-10-13 → 2026-10-16)
- 11A observability (d3555ca, 2026-10-13): backend/app/observability (metrics/health/logging+trace), ObservabilitySettings, 33 focused tests + plan/records docs.
- 11B secret management & security hardening (5f6a9a2, 2026-10-14): .gitignore (.env protection), config/secrets.py (env-only SecretSettings), redaction key extension, RCD-15-C allowlist update; 16 tests; FINDING-1/2/3 recorded (1 -> fixed by 11C, 2/3 minor open).
- 11C core redaction unification (f4db8e2, 2026-10-15): core REDACT_KEYS as single source of truth (23 keys); observability EXTENDED aliased; 6 mutation-verified tests; FINDING-1 closed.
- 11D dashboard foundation (this entry, SHA pending): backend/app/dashboard read-only RBAC (viewer/operator/admin over six view_* actions, deny-by-default) + closed-schema DashboardState; 40 tests; transport (web) deferred to a future separately-authorized batch.
