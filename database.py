

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cf4e51dcd41c4679932f77d8b513d638-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY4NjE5MTQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiNTM5LTAyMDEtN2FiYS05YzNiLTBlZWIzNmUyMzBhNCJdfSwicnciOnsibnMiOlsiMDE5ZGI1MzktMDIwMS03YWJhLTljM2ItMGVlYjM2ZTIzMGE0Il19fSwicmlkIjoiMzJlMWM5OTEtMjUxMS00YzJkLTgyNmUtYWQyZmQwY2RmZDVkIn0.beLVIicUEYMQnblgoBn5UgZCnL2F7UkOniD2V4Zfjhk-MezhtLnT797oWfVM5kjKoQV4iasE8lpjIK_Ba3GFCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

