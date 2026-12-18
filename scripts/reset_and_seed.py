import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))

from app.db import SessionLocal
from app.models import Session, Message
import uuid
import json

db = SessionLocal()

# Delete existing
db.query(Message).delete()
db.query(Session).delete()
db.commit()

# Sample 1: Math+weather chained flow (USD)
s1_id = str(uuid.uuid4())
db.add(Session(id=s1_id))

db.add(Message(session_id=s1_id, role="user", content="I want to plan an event in Seattle for 50 people with a budget of $20 per person."))

tool_calls1 = [
  {
    "id": "call_123",
    "type": "function",
    "function": {
      "name": "get_weather",
      "arguments": '{"city":"Seattle"}'
    }
  },
  {
    "id": "call_456",
    "type": "function",
    "function": {
      "name": "calculate_event_cost",
      "arguments": '{"headcount":50,"base_budget":20,"weather_risk":false,"currency":"USD"}'
    }
  }
]
db.add(Message(session_id=s1_id, role="assistant", tool_name="tool_calls", content=json.dumps(tool_calls1)))

res1 = {
  "city": "Seattle",
  "country": "United States",
  "precipitation_chance": 0,
  "temperature": 75,
  "forecast_date": "2026-07-05"
}
db.add(Message(session_id=s1_id, role="tool", tool_name="call_123", content=json.dumps(res1)))

res2 = {
  "headcount": 50,
  "base_budget": 20,
  "backup_cost_delta": 0.0,
  "weather_risk": False,
  "final_per_person_cost": 20.0,
  "currency": "USD",
  "total_cost": 1000.0
}
db.add(Message(session_id=s1_id, role="tool", tool_name="call_456", content=json.dumps(res2)))

db.add(Message(session_id=s1_id, role="assistant", content="The weather in Seattle shows no chance of precipitation today, so there's no weather risk for your event. Given your plans for 50 people and a budget of $20 per person, everything aligns perfectly, and there is no need for contingency budgeting.\n\nYou can proceed with your event planning! If you need help with anything else, just let me know."))

plan_summary1 = {
  "city": "Seattle",
  "headcount": 50,
  "base_budget": 20,
  "backup_cost_delta": 0,
  "weather_risk": False,
  "final_per_person_cost": 20,
  "currency": "USD",
  "recommendation": "You can proceed with your event planning!",
  "precip_chance": 0,
  "temp": 75,
  "date": "2026-07-05"
}
db.add(Message(session_id=s1_id, role="assistant", tool_name="plan_summary", content=json.dumps(plan_summary1)))


# Sample 2: Math+weather chained flow (INR)
s2_id = str(uuid.uuid4())
db.add(Session(id=s2_id))
db.add(Message(session_id=s2_id, role="user", content="Let's organize a rooftop party in Mumbai for 20 people, budget is ₹15000 per person."))

tool_calls2 = [
  {
    "id": "call_abc",
    "type": "function",
    "function": {
      "name": "get_weather",
      "arguments": '{"city":"Mumbai"}'
    }
  },
  {
    "id": "call_def",
    "type": "function",
    "function": {
      "name": "calculate_event_cost",
      "arguments": '{"headcount":20,"base_budget":15000,"weather_risk":true,"currency":"INR"}'
    }
  }
]
db.add(Message(session_id=s2_id, role="assistant", tool_name="tool_calls", content=json.dumps(tool_calls2)))

res3 = {
  "city": "Mumbai",
  "country": "India",
  "precipitation_chance": 100,
  "temperature": 82,
  "forecast_date": "2026-07-06"
}
db.add(Message(session_id=s2_id, role="tool", tool_name="call_abc", content=json.dumps(res3)))

res4 = {
  "headcount": 20,
  "base_budget": 15000,
  "backup_cost_delta": 4500.0,
  "weather_risk": True,
  "final_per_person_cost": 19500.0,
  "currency": "INR",
  "total_cost": 390000.0
}
db.add(Message(session_id=s2_id, role="tool", tool_name="call_def", content=json.dumps(res4)))

db.add(Message(session_id=s2_id, role="assistant", content="There's a high chance of rain in Mumbai today (100% precipitation chance), which means we'll need a contingency plan for your rooftop party. As a result, additional costs will be incurred for backup arrangements.\n\nBased on your budget and the need for backup, the total cost for your event will be ₹390,000, with a final per-person cost of ₹19,500. \n\nIf you're ready to proceed, consider making arrangements to ensure everyone's comfort, or let me know if you need assistance with anything else!"))

plan_summary2 = {
  "city": "Mumbai",
  "headcount": 20,
  "base_budget": 15000,
  "backup_cost_delta": 4500,
  "weather_risk": True,
  "final_per_person_cost": 19500,
  "currency": "INR",
  "recommendation": "Consider making arrangements to ensure everyone's comfort.",
  "precip_chance": 100,
  "temp": 82,
  "date": "2026-07-06"
}
db.add(Message(session_id=s2_id, role="assistant", tool_name="plan_summary", content=json.dumps(plan_summary2)))


# Sample 3: Icebreaker question
s3_id = str(uuid.uuid4())
db.add(Session(id=s3_id))
db.add(Message(session_id=s3_id, role="user", content="What's a good icebreaker game for 12 people?"))
db.add(Message(session_id=s3_id, role="assistant", content="Two Truths and a Lie is a classic icebreaker that works really well for small groups of around 12 people. Everyone goes around the circle and shares three statements about themselves—two true, one false. The rest of the group has to guess which one is the lie. It’s a great way to learn fun, unexpected facts about each other!"))

db.commit()
print("Seeded data.")
