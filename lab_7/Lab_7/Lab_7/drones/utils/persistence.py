"""Persistence utilities for saving and loading mission data"""
import json
import pickle
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime


class MissionPersistence:
    """Handle saving and loading mission data"""
    
    def __init__(self, storage_dir: str = "mission_data"):
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(exist_ok=True)
    
    def save_mission_result(self, mission_id: str, result: Dict[str, Any]) -> str:
        """Save mission result to JSON file"""
        filepath = self.storage_dir / f"{mission_id}_result.json"
        
        result['saved_at'] = datetime.now().isoformat()
        
        with open(filepath, 'w') as f:
            json.dump(result, f, indent=2, default=str)
        
        print(f"[PERSISTENCE] Mission result saved to {filepath}")
        return str(filepath)
    
    def load_mission_result(self, mission_id: str) -> Optional[Dict[str, Any]]:
        """Load mission result from JSON file"""
        filepath = self.storage_dir / f"{mission_id}_result.json"
        
        if not filepath.exists():
            print(f"[PERSISTENCE] No result found for mission {mission_id}")
            return None
        
        with open(filepath, 'r') as f:
            result = json.load(f)
        
        print(f"[PERSISTENCE] Mission result loaded from {filepath}")
        return result
    
    def save_mission_binary(self, mission_id: str, data: Any) -> str:
        """Save mission data as binary pickle file"""
        filepath = self.storage_dir / f"{mission_id}_data.pkl"
        
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        
        print(f"[PERSISTENCE] Binary data saved to {filepath}")
        return str(filepath)
    
    def load_mission_binary(self, mission_id: str) -> Optional[Any]:
        """Load mission data from binary pickle file"""
        filepath = self.storage_dir / f"{mission_id}_data.pkl"
        
        if not filepath.exists():
            print(f"[PERSISTENCE] No binary data found for mission {mission_id}")
            return None
        
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
        
        print(f"[PERSISTENCE] Binary data loaded from {filepath}")
        return data
    
    def list_missions(self) -> list:
        """List all saved missions"""
        json_files = list(self.storage_dir.glob("*_result.json"))
        mission_ids = [f.stem.replace("_result", "") for f in json_files]
        return sorted(mission_ids)
    
    def delete_mission(self, mission_id: str) -> bool:
        """Delete all data for a mission"""
        deleted = False
        
        json_file = self.storage_dir / f"{mission_id}_result.json"
        if json_file.exists():
            json_file.unlink()
            deleted = True
        
        pkl_file = self.storage_dir / f"{mission_id}_data.pkl"
        if pkl_file.exists():
            pkl_file.unlink()
            deleted = True
        
        if deleted:
            print(f"[PERSISTENCE] Deleted data for mission {mission_id}")
        
        return deleted
    
    def get_storage_stats(self) -> Dict[str, Any]:
        """Get storage statistics"""
        json_files = list(self.storage_dir.glob("*_result.json"))
        pkl_files = list(self.storage_dir.glob("*_data.pkl"))
        
        total_size = sum(f.stat().st_size for f in json_files + pkl_files)
        
        return {
            "total_missions": len(json_files),
            "json_files": len(json_files),
            "binary_files": len(pkl_files),
            "total_size_bytes": total_size,
            "total_size_mb": round(total_size / (1024 * 1024), 2),
            "storage_dir": str(self.storage_dir)
        }