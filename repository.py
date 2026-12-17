from itertools import count
from datetime import datetime,timezone
from threading import Lock
from models import Ticket, TicketCreate

class TicketRepository:
  def __init__(self):
    self._tickets : dict[int, Ticket] = {}
    self._ids = count(1)
    self.lock = Lock()

  def add(self, ticketCreate : TicketCreate) -> Ticket:
    ticket = Ticket(id=next(self._ids), status = "open", created_at=datetime.now(timezone.utc),
    **ticketCreate.model_dump())
    self._tickets[ticket.id] = ticket
    return ticket

  def get(self, ticket_id : int) -> Ticket | None:
    return self._tickets.get(ticket_id)

  def list_all(self) -> list[Ticket]:
    return list(self._tickets.values())

  def save(self, ticket : Ticket) -> Ticket:
    self._tickets[ticket.id] = ticket
    return ticket

  def delete(self, ticket_id : int) -> None:
    del self._tickets[ticket_id]

  def find_by_email(self, email) -> Ticket | None:
    for ticket in self._tickets.values():
      if ticket.customer_email.lower() == email.lower():
        return ticket
    return None

  def find_by_title(self, title):
    for ticket in self._tickets.values():
      if ticket.title.lower() == title.lower():
        return ticket
    return None

def RepositoryTest():
  example = TicketCreate(
    title="adad",
    description="vfvf",
    priority="low",
    customer_email="yes@example.com"
  )

  TR = TicketRepository()

  TR.add(example)

  print("list all")
  print(TR.list_all())

  print("get")
  ret = TR.get(1)
  print(ret)
  ret = None

  print("find by email")
  ret = TR.find_by_email(example.customer_email)
  print(ret)
  ret = None

  print("find by title")
  ret = TR.find_by_title(example.title)
  print(ret)
  ret = None



if __name__ == "__main__":
  RepositoryTest()