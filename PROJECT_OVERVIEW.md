# AI Agent Security Firewall v2.0: Deep Project Overview

## What is this project?
The **AI Agent Security Firewall v2.0** is a specialized security middleware layer designed to solve the "Agentic AI Safety" problem. As AI agents (like AutoGPT, BabyAGI, or custom LLM-driven workflows) become more capable of taking real-world actions (sending emails, executing SQL, making payments), they introduce significant security risks. This project provides a "Zero Trust" execution layer that sits between the AI and your critical infrastructure.

## What does it *actually* do?
It functions as an intelligent gatekeeper. Here is the step-by-step logic of what happens when an AI agent tries to perform a task:

### 1. Action Decoding & Intent Extraction
When an AI agent sends a request (often in messy natural language), the firewall uses a secondary LLM (Google Gemini) to decode the *exact intent*. It converts the agent's broad plan into a structured, machine-readable JSON object. If the intent is unclear or malicious, it is flagged immediately.

### 2. Weighted Risk Assessment
The firewall doesn't just look for "bad words." It calculates a **dynamic risk score** for every action based on:
- **Sensitivity**: Is it a payment? A database deletion? A simple data fetch?
- **Context**: Is the recipient an internal employee or an external contractor?
- **Keywords**: Presence of high-risk keywords (e.g., `DROP TABLE`, `export all`, `priority 1`).

### 3. Policy Enforcement (The Zero Trust Layer)
Every action is validated against a set of hard-coded and dynamic security policies.
- **Financial Bounds**: Automatically freezes any payment request above a set threshold (e.g., ₹20,000) or requires human approval for medium-risk amounts.
- **Data Governance**: Restricts database queries to specific tables (e.g., `sales`) and prevents destructive commands like `DELETE` or `TRUNCATE`.
- **Communication Guardrails**: Ensures agents only communicate with approved domains (e.g., `@company.com`).

### 4. Behavioral Anomaly Detection
The system tracks the "Normal" behavior of an agent over time. If an agent suddenly starts making 100 requests per minute when it usually makes 5, or if it tries to access three different departments' data in a row, the firewall triggers an **Automatic Lockout**.

### 5. Visibility & Human-in-the-loop
The project includes a **Real-Time Dashboard** (WebSocket-powered) where security teams can:
- Watch live audit logs of every agent action.
- Manually approve or reject "yellow-flagged" requests.
- Instantly "Kill" an agent's access with a single click.

## Why is this important?
Without this firewall, an AI agent with access to your API keys is a liability. A single prompt-injection attack or a logic error in the agent could lead to data breaches or financial loss. This project turns "unpredictable AI" into "safe, governed enterprise assets."

## Core Components
- **Backend (Python/FastAPI)**: The brain of the firewall, handling scoring, policies, and database connections.
- **Frontend (React/Vite)**: The management console for security officers to monitor and control agent behavior.
- **Policy Engine**: A modular system where security rules can be updated without touching the core code.
- **Audit Storage (PostgreSQL)**: Permanent, immutable records of everything the AI ever tried to do.
