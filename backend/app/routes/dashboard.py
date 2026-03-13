from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.core.database import db
from app.models.scan import ScanStatistics

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/statistics", response_model=ScanStatistics)
async def statistics(user=Depends(get_current_user)):

    scans = await db.scans.find({"user_id": user.id}).to_list(1000)

    scan_ids = [s["id"] for s in scans] if scans else []

    if not scan_ids:
        return ScanStatistics(
            total_scans=0,
            completed_scans=0,
            total_vulnerabilities=0,
            high_risk_count=0,
            medium_risk_count=0,
            low_risk_count=0
        )

    total_vulns = await db.vulnerabilities.count_documents({
        "scan_id": {"$in": scan_ids}
    })

    high_risk_count = await db.vulnerabilities.count_documents({
        "scan_id": {"$in": scan_ids},
        "severity": {"$in": ["High", "Critical"]}
    })

    medium_risk_count = await db.vulnerabilities.count_documents({
        "scan_id": {"$in": scan_ids},
        "severity": "Medium"
    })

    low_risk_count = await db.vulnerabilities.count_documents({
        "scan_id": {"$in": scan_ids},
        "severity": "Low"
    })

    completed_scans = len([s for s in scans if s.get("status") == "completed"])

    return ScanStatistics(
        total_scans=len(scans),
        completed_scans=completed_scans,
        total_vulnerabilities=total_vulns,
        high_risk_count=high_risk_count,
        medium_risk_count=medium_risk_count,
        low_risk_count=low_risk_count
    )