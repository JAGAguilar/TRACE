from neo4j import GraphDatabase
from pydantic import BaseModel
from typing import List, Tuple, Optional
from datetime import date
import json

# Config (replace if you're using env variables or a config file)
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "12345678"  # Change this to your actual password

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

class Project(BaseModel):
    id: str
    name: str
    owner: str
    isLocked: bool = False
    files: List[str] = []
    IPList: List[Tuple[str, int]] = []

class ProjectManager(BaseModel):
    name: str
    owner: str
    IPList: List[Tuple[str, int]]
    dateRange: Optional[Tuple[date, date]] = None
    locked: bool = False

class bruteForceResults(BaseModel):
    id: str
    bruteForceResults: list

class crawlerResuls(BaseModel):
    id: str
    crawlerResuls: list

class fuzzerResults(BaseModel):
    id: str
    fuzzerResults: list

# def get_results_by_project_id(project_id: str) -> results:
#     with driver.session() as session:
#         result = session.run("""
#             MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
#             RETURN r.crawlerResults AS crawlerResults, r.bruteForceResults AS bruteForceResults, r.fuzzerResults AS fuzzerResults
#         """, project_id=project_id)
#         record = result.single()
#         if not record:
#             raise Exception("No results found for the given project ID")
#         return results(
#             crawlerResults=record["crawlerResults"],
#             bruteForceResults=record["bruteForceResults"],
#             fuzzerResults=record["fuzzerResults"]
#         )
    
def get_latest_fuzzer_results_by_project_id(project_id: str) -> fuzzerResults:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.fuzzerResults AS fuzzerResults
            ORDER BY r.timestamp DESC
            LIMIT 1
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return fuzzerResults(
            fuzzerResults=record["fuzzerResults"]
        )
    
def get_latest_bruteforce_results_by_project_id(project_id: str) -> bruteForceResults:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.bruteForceResults AS bruteForceResults
            ORDER BY r.timestamp DESC
            LIMIT 1
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return bruteForceResults(
            bruteForceResults=record["bruteForceResults"]
        )
    
def get_latest_crawler_results_by_project_id(project_id: str) -> crawlerResuls:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.crawlerResults AS crawlerResults
            ORDER BY r.timestamp DESC
            LIMIT 1
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return crawlerResuls(
            crawlerResults=record["crawlerResults"]
        )

def get_fuzzer_results_by_project_id(project_id: str) -> fuzzerResults:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.fuzzerResults AS fuzzerResults
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return fuzzerResults(
            fuzzerResults=record["fuzzerResults"]
        )
    
def get_bruteforce_results_by_project_id(project_id: str) -> bruteForceResults:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.bruteForceResults AS bruteForceResults
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return bruteForceResults(
            bruteForceResults=record["bruteForceResults"]
        )
    
def get_crawler_results_by_project_id(project_id: str) -> crawlerResuls:
    with driver.session() as session:
        result = session.run("""
            MATCH (p:Project {id: $project_id})-[:HAS_RESULTS]->(r:Results)
            RETURN r.crawlerResults AS crawlerResults
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("No results found for the given project ID")
        return crawlerResuls(
            crawlerResults=record["crawlerResults"]
        )

import json

def create_results_fuzzer(fuzzer_results_id: int, fuzzer_results: list): 
    with driver.session() as session:
        session.run(
            """
            CREATE (u:Results {
                id: $results_id,
                fuzzer_results: $fuzzer_results,
            })
            """,
            results_id=fuzzer_results_id,
            fuzzer_results=json.dumps(fuzzer_results)
        )

def create_results_bruteforce(bruteforce_results_id: int, bruteforcer_results: list):
    with driver.session() as session:
        session.run(
            """
            CREATE (u:Results {
                id: $results_id,
                bruteforcer_results: $bruteforcer_results
            })
            """,
            results_id=bruteforce_results_id,
            bruteforcer_results=json.dumps(bruteforcer_results)
        )

def create_results_crawler(crawler_results_id: int, crawler_results: list):
    with driver.session() as session:
        session.run(
            """
            CREATE (u:Results {
                id: $results_id,
                crawler_results: $crawler_results
            })
            """,
            results_id=crawler_results_id,
            crawler_results=json.dumps(crawler_results)
        )

def link_results_to_project(results_id: int, project_id: str):
    with driver.session() as session:
        session.run("""
            MATCH (u:Results {id: $results_id}), (p:Project {id: $project_id})
            MERGE (u)-[:BELONGS_TO]->(p)
        """, results_id=results_id, project_id=project_id)        
    
def get_all_projects():
    with driver.session() as session:
        result = session.run("MATCH (p:Project) RETURN p")
        projects = []
        for record in result:
            node = record["p"]
            iplist_raw = node.get("IPList", "[]")
            try:
                iplist = json.loads(iplist_raw) if isinstance(iplist_raw, str) else iplist_raw
            except Exception:
                iplist = []
            projects.append({
                "id": node["id"],
                "name": node["name"],
                "owner": node["owner"],
                "isLocked": node.get("isLocked", False),
                "files": node.get("files", []),
                "IPList": iplist
            })
        return projects

def get_user_by_initials(initials: str):
    with driver.session() as session:
        result = session.run("MATCH (u:User {name: $name}) RETURN u", name=initials)
        record = result.single()
        if record:
            user_node = record["u"]
            return {
                "id": user_node["id"],
                "name": user_node["name"],
                "role": user_node.get("role", "analyst")
            }
        return None  # clearly return None if not found


def create_user_node(initials: str, role: str) -> int:
    with driver.session() as session:
        result = session.run("MATCH (u:User) RETURN COALESCE(MAX(u.id), 0) + 1 AS newId")
        new_id = result.single()["newId"]

        session.run(
            "CREATE (u:User {id: $id, name: $name, role: $role})",
            id=new_id, name=initials, role=role
        )
        return new_id


def verify_user(user_id: int, name: str):
    with driver.session() as session:
        result = session.run("MATCH (u:User {id: $id, name: $name}) RETURN u", id=user_id, name=name)
        return result.single() is not None

def create_project_node(project: Project):
    with driver.session() as session:
        # Convert IPList from tuples to lists, then JSON stringify
        json_iplist = json.dumps([list(item) for item in project.IPList])
        
        session.run("""
            MERGE (p:Project {id: $id})
            SET p.name = $name,
                p.owner = $owner,
                p.isLocked = $isLocked,
                p.files = $files,
                p.IPList = $iplist
        """, 
        id=project.id,
        name=project.name,
        owner=project.owner,
        isLocked=project.isLocked,
        files=project.files,
        iplist=json_iplist)

def create_project_manager_node(pm: ProjectManager):
    with driver.session() as session:
        session.run("""
            MERGE (pm:ProjectManager {name: $name})
            SET pm.owner = $owner,
                pm.IPList = $IPList,
                pm.dateRange = $dateRange,
                pm.locked = $locked
        """, name=pm.name,
             owner=pm.owner,
             IPList=json.dumps(pm.IPList),
             dateRange=str(pm.dateRange),
             locked=pm.locked)

def link_owner_to_project(initials: str, project_id: str):
    with driver.session() as session:
        session.run("""
            MATCH (u:User {name: $initials}), (p:Project {id: $project_id})
            MERGE (u)-[:OWNS]->(p)
        """, initials=initials, project_id=project_id)

def get_project_node(project_id: str):
    with driver.session() as session:
        result = session.run("MATCH (p:Project {id: $id}) RETURN p", id=project_id)
        record = result.single()
        if not record:
            raise Exception("Project not found")
        node = record["p"]
        iplist_raw = node.get("IPList", "[]")
        try:
            iplist = json.loads(iplist_raw) if isinstance(iplist_raw, str) else iplist_raw
        except Exception:
            iplist = []
        return {
            "id": node["id"],
            "name": node["name"],
            "owner": node["owner"],
            "isLocked": node.get("isLocked", False),
            "files": node.get("files", []),
            "IPList": iplist
        }

def get_project_owner_node(project_id: str):
    with driver.session() as session:
        result = session.run("""
            MATCH (u:User)-[:OWNS]->(p:Project {id: $project_id})
            RETURN u
        """, project_id=project_id)
        record = result.single()
        if not record:
            raise Exception("Owner not found")
        node = record["u"]
        return {"id": node["id"], "name": node["name"]}

def update_project_owner(project_id: str, new_owner: str):
    with driver.session() as session:
        session.run("MATCH (p:Project {id: $id}) SET p.owner = $new_owner", id=project_id, new_owner=new_owner)

def update_project_id(old_id: str, new_id: str):
    with driver.session() as session:
        session.run("MATCH (p:Project {id: $old_id}) SET p.id = $new_id", old_id=old_id, new_id=new_id)

def update_project_lock(project_id: str, lock: bool):
    with driver.session() as session:
        session.run("""
            MATCH (p:Project {id: $id})
            SET p.isLocked = $lock
        """, id=project_id, lock=lock)

def link_user_access_to_project(user_id: int, project_id: str):
    with driver.session() as session:
        session.run("""
            MERGE (u:User {id: $user_id})
            MERGE (p:Project {id: $project_id})
            MERGE (u)-[:ACCESSED]->(p)
        """, user_id=user_id, project_id=project_id)

def get_all_users():
    with driver.session() as session:
        result = session.run("MATCH (u:User) RETURN u")
        return [
            {
                "id": record["u"]["id"],
                "name": record["u"]["name"]
            }
            for record in result
        ]
    
def delete_project_node(project_id: str):
    with driver.session() as session:
        session.run("MATCH (p:Project {id: $id}) DETACH DELETE p", id=project_id)

def delete_project_and_results(project_id: str):
    with driver.session() as session:
        session.run("""
            MATCH (p:Project {id: $id})<-[:BELONGS_TO]-(r:Results)
            DETACH DELETE p, r
        """, id=project_id)

def user_owns_project(user_id: int, project_id: str) -> bool:
    with driver.session() as session:
        result = session.run("""
            MATCH (u:User {id: $user_id})-[:OWNS]->(p:Project {id: $project_id})
            RETURN COUNT(p) > 0 AS owns
        """, user_id=user_id, project_id=project_id)
        record = result.single()
        return record and record["owns"]

def get_recently_accessed_projects(user_id: int):
    with driver.session() as session:
        result = session.run("""
            MATCH (u:User {id: $user_id})-[:ACCESSED]->(p:Project)
            RETURN p.id AS id, p.name AS name
            ORDER BY p.name
            LIMIT 5
        """, user_id=user_id)
        return [{"id": record["id"], "name": record["name"]} for record in result]
    
def log_user_project_access(user_id: int, project_id: str):
    with driver.session() as session:
        session.run("""
            MATCH (u:User {id: $user_id}), (p:Project {id: $project_id})
            MERGE (u)-[:ACCESSED]->(p)
        """, user_id=user_id, project_id=project_id)


def user_is_project_owner(initials: str, project_id: str) -> bool:
    with driver.session() as session:
        result = session.run("""
            MATCH (u:User {name: $initials})-[:OWNS]->(p:Project {id: $project_id})
            RETURN COUNT(p) > 0 AS isOwner
        """, initials=initials, project_id=project_id)
        record = result.single()
        return record and record["isOwner"]
