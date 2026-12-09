from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student-management-system"
DATABASE_URL= "postgresql+psycopg2://student_mgmt_vw5z_user:yaDAPqtEbbKL4ML6uyh8TIlNFpGiyyr4@dpg-dcce25142hec73d42b8g-a.oregon-postgres.render.com/student_mgmt_vw5z"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush = False, bind=engine)
Base = declarative_base()