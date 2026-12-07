from sqlalchemy import create_engine, false
from sqlalchemy.orm import sessionmaker

url="mysql+pymysql://root:danna21@localhost/semillas"

engine=create_engine(url)

sessionLocal=sessionmaker(
autocommit=false,
autoflush=false,
bind=engine
)