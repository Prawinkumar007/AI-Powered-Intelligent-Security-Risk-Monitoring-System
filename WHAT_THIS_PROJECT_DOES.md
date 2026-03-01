# What This Project Actually Does

This repository is a working demo of a **Zero Trust “execution firewall”** for autonomous AI agents.

Instead of letting an agent directly hit sensitive systems (database, payments, email), the agent sends a natural-language request to this service, and the service **parses, scores, validates, logs, and only then executes** (or blocks) the action.

## End-to-end flow (what happens on `/agent/interact`)

1. The user authenticates and gets a JWT.
2. The user sends a prompt to the firewall (example: "Show me sales for January").
3. The backend converts the prompt into a structured action:
   - `action_type`: `database_query`, `payment_request`, `send_email`, etc.
   - `parameters`: action arguments (SQL query, amount, recipient, email subject, ...)
4. The backend computes a **risk score** and assigns a risk level (`LOW` / `MEDIUM` / `HIGH`).
5. A **policy engine** enforces hard limits (Zero Trust):
   - Payments above thresholds are blocked or require approval.
   - Email recipients are limited to approved domains.
   - SQL is restricted to safe, read-only queries.
   - Bulk export is blocked.
6. A **behavior monitor** checks rate limits and anomaly signals and can lock out an agent after repeated high-risk violations.
7. If allowed, the backend executes the action against a mock API or the database.
8. Everything is recorded:
   - `audit_logs` table stores the prompt, parsed action, risk, decision, and final status.
   - `security_alerts` table stores high-severity security events.
   - Optional “SIEM mock” log file receives high-risk events.
9. The UI (frontend) displays logs/alerts in near real-time (WebSocket).

## What “systems” are simulated in this repo

- **Database**
  - Stores sample `sales` rows.
  - Allows only safe `SELECT` queries (enforced by validator + policy).

- **Payment API (mock)**
  - Simulates payment processing and returns a synthetic transaction id.

- **Email API (mock)**
  - Simulates sending email and enforces a basic per-recipient rate limit.

## What the frontend is for

The React UI is a lightweight security dashboard used to:

- Login and obtain a token.
- Send “agent prompts” to the firewall.
- View audit logs and security alerts.
- Observe real-time updates from the backend via WebSocket.

## Why this matters

Autonomous agents can be tricked (prompt injection), can hallucinate unsafe commands, or can malfunction. This project demonstrates how to convert agent actions into **governed, auditable, policy-checked operations** so you can safely integrate AI agents into enterprise workflows.

## Quick usage

- Backend: `http://127.0.0.1:8000` (docs at `/docs`)
- Frontend: `http://localhost:5173`
- Default users:
  - `admin / admin123`
  - `analyst / analyst123`
  - `user / user123`
