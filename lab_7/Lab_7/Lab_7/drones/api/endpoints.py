from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from ..factory.mission_factory import MissionFactory
from ..factory.config_loader import ConfigLoader


router = APIRouter()
factory = MissionFactory()

mission_storage: Dict[str, Dict[str, Any]] = {}


class MissionRequest(BaseModel):
    """Request model for mission execution"""
    mission_id: str
    mission_type: str
    environment_type: str
    platform_type: str
    mode: str = "single"
    target_area: Dict[str, float]
    base_area: Dict[str, float]
    thresholds: Optional[Dict[str, float]] = None
    behavior_params: Optional[Dict[str, Any]] = None


class MissionResponse(BaseModel):
    """Response model for mission execution"""
    mission_id: str
    status: str
    message: str


@router.post("/mission/run", response_model=MissionResponse)
def run_mission(request: MissionRequest):
    """Execute a drone mission"""
    try:
        config_dict = request.dict()
        
        ConfigLoader.validate_config(config_dict)
        
        mission = factory.create_from_dict(config_dict)
        
        mission_storage[request.mission_id] = {
            "status": "RUNNING",
            "result": None
        }
        
        result = mission.execute_mission()
        
        mission_storage[request.mission_id] = {
            "status": result.get("status", "UNKNOWN"),
            "result": result
        }
        
        return MissionResponse(
            mission_id=request.mission_id,
            status=result.get("status", "COMPLETED"),
            message=f"Mission {request.mission_id} completed"
        )
    
    except Exception as e:
        mission_storage[request.mission_id] = {
            "status": "ERROR",
            "result": {"error": str(e)}
        }
        
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mission/status/{mission_id}")
def get_mission_status(mission_id: str):
    """Get the status of a mission"""
    if mission_id not in mission_storage:
        raise HTTPException(status_code=404, detail=f"Mission {mission_id} not found")
    
    return {
        "mission_id": mission_id,
        "status": mission_storage[mission_id]["status"]
    }


@router.get("/mission/result/{mission_id}")
def get_mission_result(mission_id: str):
    """Get the full result of a mission"""
    if mission_id not in mission_storage:
        raise HTTPException(status_code=404, detail=f"Mission {mission_id} not found")
    
    mission_data = mission_storage[mission_id]
    
    if mission_data["result"] is None:
        return {
            "mission_id": mission_id,
            "status": mission_data["status"],
            "message": "Mission still running or no result available"
        }
    
    return mission_data["result"]


@router.get("/mission/list")
def list_missions():
    """List all missions"""
    return {
        "total_missions": len(mission_storage),
        "missions": [
            {
                "mission_id": mid,
                "status": data["status"]
            }
            for mid, data in mission_storage.items()
        ]
    }


@router.delete("/mission/{mission_id}")
def delete_mission(mission_id: str):
    """Delete a mission from storage"""
    if mission_id not in mission_storage:
        raise HTTPException(status_code=404, detail=f"Mission {mission_id} not found")
    
    del mission_storage[mission_id]
    
    return {
        "mission_id": mission_id,
        "message": "Mission deleted"
    }


@router.get("/examples/{mission_type}")
def get_example_config(mission_type: str):
    """Get example configuration for a mission type"""
    try:
        config = ConfigLoader.get_example_config(mission_type)
        return config
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))