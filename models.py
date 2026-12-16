from fastapi import FastAPI
from pydantic import BaseModel,Field
from itertools import count
from datetime import datetime

priorities = ["low", "medium", "high", "urgent"]

counter = count(1)

class TicketCreate(BaseModel):
  title : str = Field(min_length=3, max_length=120)
  description : str  = Field(default="", max_length=1000)
  priority : str  = Field(default="medium", pattern=r"^(low|medium|high|urgent)$")
  customer_email : str  = Field(pattern=r"^.*@.*\..*$")

class Ticket(TicketCreate):
  id : int = 0
  status : str = ""
  created_at : datetime = None

 

'''
class Ticket(TicketCreate):
  id : int = Field(default_factory=lambda: next(counter))
  status : str = "open"
  created_at : datetime = Field(default_factory=datetime.now)
'''


def ModelsTest():
  example = TicketCreate(
    title="adad",
    description="vfvf",
    priority="low",
    customer_email="yes@example.com"
  )

  example2 = Ticket(
    title="adad",
    description="vfvf",
    priority="low",
    customer_email="yes@example.com"
  )

  print(example)
  print(example2)

if __name__ == "__main__":
  ModelsTest()