from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL = "mysql+pymysql://root:060207@127.0.0.1:3306/dishing"

engine = create_engine(DB_URL)
LocalSession = sessionmaker(
    autoflush = False,
    bind = engine,
    expire_on_commit = False,
    autocommit = False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

