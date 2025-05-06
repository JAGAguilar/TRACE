from fastapi import APIRouter, Form
import mysql.connector
from typing import List, Dict, Any

from services.db_enumerator_service import store_db_enumeration_results

router = APIRouter(prefix="/tools/db-enumerator", tags=["db_enumerator"])

PII_KEYWORDS = ["user", "email", "name", "ssn", "dob", "address", "phone"]

@router.post("/")
def enumerate_database(
    host: str = Form(...),
    port: int = Form(...),
    username: str = Form(...),
    password: str = Form(...),
    project_id: str = Form(...)
):
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=username,
            password=password
        )
        cursor = conn.cursor()

        # Get MySQL version
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]

        # List databases
        cursor.execute("SHOW DATABASES")
        databases = [db[0] for db in cursor.fetchall()]

        result_summary: List[Dict[str, Any]] = []

        for db in databases:
            cursor.execute(f"USE `{db}`")
            cursor.execute("SHOW TABLES")
            tables = [t[0] for t in cursor.fetchall()]
            pii_tables = [t for t in tables if any(k in t.lower() for k in PII_KEYWORDS)]

            result_summary.append({
                "database": db,
                "total_tables": len(tables),
                "tables": tables,
                "pii_tables": pii_tables
            })

        final_result = {
            "status": "success",
            "version": version,
            "databases": result_summary
        }

        # Save results to Neo4j
        store_db_enumeration_results(project_id, final_result)

        return final_result

    except mysql.connector.Error as e:
        return {"status": "error", "message": f"MySQL Error: {str(e)}"}

    except Exception as e:
        return {"status": "error", "message": f"Unexpected Error: {str(e)}"}
