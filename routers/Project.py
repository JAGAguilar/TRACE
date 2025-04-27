from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from models.Project import Project
from services.logger import Logger
from services.neo4j_service import (
    create_project_node,
    get_all_projects,
    get_project_node,
    update_project_lock,
    get_recently_accessed_projects,
    log_user_project_access,
    link_owner_to_project,
    user_is_project_owner
)
from typing import List, Tuple

router = APIRouter()
project_db: dict[str, Project] = {}

@router.get("/project")
def get_all_projects_route():
    return get_all_projects()

@router.post("/project/create")
def create_project(project: Project):
    Logger.set_project(project.name)
    if project.id in project_db:
        raise HTTPException(status_code=400, detail="Project ID already exists.")
    
    project_db[project.id] = project
    create_project_node(project)  # Save project node to Neo4j
    link_owner_to_project(project.owner, project.id)  # ✅ Add this to create ownership link

    return {"success": True, "message": f"Project '{project.name}' created."}


@router.get("/project/{project_id}")
def get_project(project_id: str, requester_id: int = 0):
    try:
        project_data = get_project_node(project_id)
        
        Logger.set_project(str(project_data.name))
        return { "project": project_data }
    except Exception:
        raise HTTPException(status_code=404, detail="Project not found.")


# ✅ NEW LOCK TOGGLE ENDPOINT
class LockToggleRequest(BaseModel):
    user_id: int
    initials: str
    lock: bool

@router.put("/project/{project_id}/lock-toggle")
def toggle_project_lock(project_id: str, payload: LockToggleRequest):
    if not user_is_project_owner(payload.initials, project_id):
        raise HTTPException(
            status_code=403,
            detail="Only the Lead Analyst (owner) with matching initials can lock/unlock this project."
        )

    update_project_lock(project_id, payload.lock)
    return {"message": f"Project {'locked' if payload.lock else 'unlocked'} successfully."}


@router.put("/project/{project_id}/name")
def update_project_name(project_id: str, new_name: str):
    project = project_db.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found.")
    result = project.set_project_name(new_name)
    return {"success": result}

@router.put("/project/{project_id}/owner")
def set_owner(project_id: str, initials: str, owner_id: str):
    project = project_db.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found.")
    project.set_owner(initials, owner_id)
    return {"success": True}

@router.post("/project/{project_id}/iplist")
def import_ip_list(project_id: str, ip_list: List[Tuple[str, int]]):
    project = project_db.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found.")
    project.import_ip_list(ip_list)
    return {"success": True, "message": "IP list updated."}

@router.get("/project/{project_id}/save")
def save_project(project_id: str):
    project = project_db.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found.")
    return project.save_project()

@router.get("/project/recent")
def get_recent_projects(user_id: int):
    try:
        recent_projects = get_recently_accessed_projects(user_id)
        return recent_projects
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch recent projects: {str(e)}")

@router.post("/project/{project_id}/access")
def log_project_access(project_id: str, user_id: int):
    try:
        log_user_project_access(user_id, project_id)
        return {"message": f"User {user_id} accessed project {project_id}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to log access: {str(e)}")
