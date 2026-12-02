from models import Base, db

Base.metadata.create_all(bind=db)
