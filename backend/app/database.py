import pyodbc

from app.config import DB_SERVER, DB_NAME, DB_DRIVER

def get_connection():
    conn_str = (
        f"Driver={{DB_SERVER}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_NAME};"
        f"DRIVER={{{DB_DRIVER}}};"
        "TrustServerCertificate=yes;"
        
    )
    
    return pyodbc.connect(conn_str)
