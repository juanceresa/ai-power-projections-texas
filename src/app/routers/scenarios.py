from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Literal, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from ..deps import get_db

router = APIRouter(prefix="/scenarios", tags=["scenarios"])

class ScenarioRequest(BaseModel):
    zone: Optional[str] = Field(default=None, description="ERCOT load zone code; if omitted, apply to all")
    start: str = Field(..., description="Start ISO date (e.g., 2026-01-01)")
    end: str = Field(..., description="End ISO date (e.g., 2026-12-31)")
    buildout_gw: float = Field(..., ge=0.0, description="Total incremental AI/data center load (GW)")
    ramp: Literal["linear", "frontloaded", "backloaded"] = "linear"

class ScenarioPreview(BaseModel):
    zone: str
    monthly_avg_lmp_change_pct: float

@router.post("/preview", response_model=List[ScenarioPreview])
async def preview_scenario(payload: ScenarioRequest, db: AsyncSession = Depends(get_db)):
    # Stub logic: return a deterministic fake percentage so you can wire up the UI.
    zones = [payload.zone] if payload.zone else ["NORTH", "SOUTH", "HOUSTON", "WEST", "SOUTH_C"]
    base = min(max(payload.buildout_gw, 0.0), 20.0)  # clamp 0..20 GW for demo
    out = []
    for z in zones:
        pct = min(50.0, 2.0 * base)  # e.g., 10 GW -> 20% placeholder
        out.append(ScenarioPreview(zone=z, monthly_avg_lmp_change_pct=pct))
    return out
