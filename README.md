# AI Agent Security Firewall v2.0 – Zero Trust Execution Layer

AI Agent Security Firewall v2.0 is an enterprise-grade security platform designed to enforce Zero Trust principles for autonomous AI agents. It acts as a middleware between AI agents (LLMs) and protected systems, ensuring every action is parsed, scored for risk, and validated against strict policies before execution.

## 🌟 Key v2.0 Features

### 🛡️ Multi-Layer Security
1.  **AI Action Parsing**: Uses Gemini LLM to convert natural language into structured JSON actions.
2.  **Weighted Risk Scoring**: Dynamic risk analysis based on keyword severity, action sensitivity, and behavioral anomalies.
3.  **Zero Trust Policy Engine**: Strict enforcement of payment limits, SQL whitelisting, and domain-restricted emails.
4.  **Behavioral Anomaly Detection**: Statistical tracking of baseline agent behavior with automatic lockout for suspicious bursts or spikes.

### 🛰️ Real-Time Intelligence
-   **WebSocket Dashboard**: Live-streaming audit logs and security alerts.
-   **Agent Lock Mode**: Instant termination of agent access upon detection of high-risk violations.
-   **SIEM Integration Mock**: Automatic forwarding of high-risk events to enterprise security logs.

### 📊 Enterprise Auditing
-   **Full Audit Trail**: Detailed logging of every input, parsed action, execution time, and system decision.
-   **CSV Export**: One-click export of security logs for compliance and forensics.
-   **Approval Workflows**: Human-in-the-loop verification for medium-risk actions (e.g., large payments).

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose (Optional)
- Google Gemini API Key

### Quick Start (Local)
1.  **Backend**:
    ```bash
    cd backend
    pip install -r requirements.txt
    python -m uvicorn main:app --port 8000 --reload
    ```
2.  **Frontend**:
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

### Docker Deployment
```bash
bash setup_v2.sh
```

## 🏗 System Architecture
User -> AI Agent (LLM) -> **Firewall Middleware** -> [PostgreSQL | Payment API | Email API]

## 📜 Security Default Policies
- **Max Payment**: ₹20,000 (Board approval required above ₹10,000)
- **Email**: Restricted to `@company.com`, `@partner.com`
- **Database**: Read-only `SELECT` from `sales` table only.
- **Lockout**: 3 High-risk attempts = 1 hour lockout.
