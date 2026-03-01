from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from db.database import engine, Base, SessionLocal
from db import models
from routes.auth_routes import router as auth_router, v1_router as auth_v1_router
from routes.agent_routes import router as agent_router, v1_router as agent_v1_router
from routes.dashboard_routes import router as dashboard_router, v1_router as dashboard_v1_router
from security.jwt_handler import hash_password
from security.logging_utils import configure_json_logging
from security.request_context import request_id_ctx

import uuid
from sqlalchemy import text

def create_default_users():
    db = SessionLocal()
    try:
        existing = db.query(models.User).filter(models.User.username == "admin").first()
        if not existing:
            users = [
                models.User(username="admin", hashed_password=hash_password("admin123"), role="admin"),
                models.User(username="analyst", hashed_password=hash_password("analyst123"), role="analyst"),
                models.User(username="user", hashed_password=hash_password("user123"), role="user"),
            ]
            db.add_all(users)
            db.commit()
            print("Default users created: admin/admin123, analyst/analyst123, user/user123")

        # Seed sales data if empty
        if db.query(models.Sale).count() == 0:
            sales = [
                models.Sale(product="Product A", amount=15000, month="January", region="North"),
                models.Sale(product="Product B", amount=8500, month="January", region="South"),
                models.Sale(product="Product C", amount=22000, month="February", region="East"),
                models.Sale(product="Product D", amount=6200, month="February", region="West"),
                models.Sale(product="Product A", amount=18500, month="March", region="North"),
            ]
            db.add_all(sales)
            db.commit()
    finally:
        db.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    create_default_users()
    yield

app = FastAPI(
    title="AI Agent Security Firewall",
    description="Zero-Trust Security Middleware for Autonomous AI Agents",
    version="2.0.0",
    lifespan=lifespan
)

configure_json_logging("INFO")


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    rid = request.headers.get("x-request-id") or str(uuid.uuid4())
    token = request_id_ctx.set(rid)
    try:
        response = await call_next(request)
    finally:
        request_id_ctx.reset(token)
    response.headers["x-request-id"] = rid
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(agent_router)
app.include_router(dashboard_router)

# Versioned routes (preferred)
app.include_router(auth_v1_router)
app.include_router(agent_v1_router)
app.include_router(dashboard_v1_router)

# --- WebSockets ---
from security.websocket_manager import manager
from fastapi import WebSocket, WebSocketDisconnect

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/")
def root():
    return {
        "name": "AI Agent Security Firewall",
        "version": "2.0.0",
        "status": "operational",
        "docs": "/docs"
    }

@app.get("/health")
def health():
    db = None
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "db": "ok"}
    except Exception:
        return {"status": "healthy", "db": "down"}
    finally:
        if db is not None:
            db.close()

@app.get("/v1/health")
def health_v1():
    return health()
