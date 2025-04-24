from neo4j import GraphDatabase

uri = "bolt://localhost:7687"
user = "neo4j"
password = "12345678"

driver = GraphDatabase.driver(uri, auth=(user, password))
DEFAULT_DATABASE = "neo4j"  # Or main database name

def create_database_if_not_exists(db_name: str):
    """Creates a Neo4j database if it doesn't exist."""
    with driver.session(database="system") as session:
        def create_db(tx, db_name):
            result = tx.run("SHOW DATABASES")
            databases = [record["name"] for record in result]
            if db_name not in databases:
                tx.run("CREATE DATABASE $dbName", dbName=db_name)
                print(f"Database '{db_name}' created.")
            else:
                print(f"Database '{db_name}' already exists.")

        session.execute_write(create_db, db_name)

def test_connection(database_name: str = DEFAULT_DATABASE):
    """Tests the connection to a specific database."""
    with driver.session(database=database_name) as session:
        result = session.run("RETURN 'Connection successful!' AS message")
        for record in result:
            print(record["message"])

test_connection()
driver.close()

def get_driver():
    return driver