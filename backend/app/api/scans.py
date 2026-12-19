from fastapi import APIRouter, HTTPException, Query

from app.models.scan import DiscoveryRequest, PortScanRequest
from app.services.network_scanner import NetworkScanner
from app.services.port_scanner import PortScanner
from app.services.risk_assessor import RiskAssessor
from app.core.database import (
    save_scan,
    get_scan_history,
    get_scan_by_id
)

router = APIRouter(prefix="/api/v1/scans", tags=["Scans"])


@router.post("/discovery")
def discover_network(request: DiscoveryRequest):
    scanner = NetworkScanner()

    try:
        return scanner.discover_hosts(request.network)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.post("/ports")
def scan_ports(request: PortScanRequest):
    scanner = PortScanner()

    try:
        return scanner.scan_ports(request.target, request.top_ports)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.post("/assessment")
def assess_network(request: PortScanRequest):
    scanner = PortScanner()
    assessor = RiskAssessor()

    try:
        scan_result = scanner.scan_ports(
            request.target,
            request.top_ports
        )

        assessment = assessor.assess(scan_result)

        scan_id, created_at = save_scan(assessment)

        assessment["scan_id"] = scan_id
        assessment["created_at"] = created_at

        return assessment

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/history")
def scan_history(limit: int = Query(default=20, ge=1, le=100)):
    return {
        "total": len(get_scan_history(limit)),
        "scans": get_scan_history(limit)
    }


@router.get("/history/{scan_id}")
def scan_details(scan_id: int):
    result = get_scan_by_id(scan_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Scan not found"
        )

    return result
