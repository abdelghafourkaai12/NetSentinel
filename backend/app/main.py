from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.scans import router as scans_router
from app.api.reports import router as reports_router

app = FastAPI(
    title="NetSentinel API",
    description="Intelligent Network Discovery & Security Assessment Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1):517[0-9]+",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scans_router)
app.include_router(reports_router)


@app.get("/")
async def root():
    return {
        "project": "NetSentinel",
        "status": "online",
        "version": "1.0.0"
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "NetSentinel Backend",
        "engine": "Nmap"
    }
