from fastapi import APIRouter
from app.services.scanner_service import run_scanner
from app.services.risk_service import portfolio_risk_summary

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/scanner")
def scanner():
    return run_scanner()

@router.get("/risk")
def risk():
    return portfolio_risk_summary()
