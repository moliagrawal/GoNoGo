import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))

from app.db import SessionLocal
from app.models import Session, Message

db = SessionLocal()

# Delete existing
db.query(Message).delete()
db.query(Session).delete()
db.commit()

print("Cleared database.")
