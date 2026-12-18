from itertools import count
from datetime import datetime,timezone
from threading import Lock
from models import Ticket, TicketCreate

class TicketRepository:
  #Constructs the TicketRepository
  def __init__(self):
    self._tickets : dict[int, Ticket] = {}
    self._ids = count(1)
    self.lock = Lock()
    self._keys : dict[str, {TicketCreate, Ticket}] = {}

  #When an entry is added, create a ticket, make new id, then add the ticket
  def add(self, ticketCreate : TicketCreate) -> Ticket:
    ticket = Ticket(id = next(self._ids), status = "open", created_at=datetime.now(timezone.utc),
    **ticketCreate.model_dump())
    self._tickets[ticket.id] = ticket
    return ticket

  #Attempt to fitch the ticket using its id
  def get(self, ticket_id : int) -> Ticket | None:
    return self._tickets.get(ticket_id)

  #Gets a list of all the tickets, excluding the list keys
  def list_all(self, status : bool | None = None) -> list[Ticket]:
    if status == None:
      return list(self._tickets.values())
    else:
      return [x for x in self._tickets.values() if x.status == status]

  #Get the id from the ticket and save it into the list
  def save(self, ticket : Ticket) -> Ticket:
    self._tickets[ticket.id] = ticket
    return ticket

  #Deletes the ticket with the specified ticket id
  def delete(self, ticket_id : int) -> None:
    del self._tickets[ticket_id]

  #Searches the list by value and finds a ticket with the same email
  def find_by_email(self, email : str) -> Ticket | None:
    for ticket in self._tickets.values():
      if ticket.customer_email.lower() == email.lower():
        return ticket
    return None

  #Searches the list by title and finds a ticket with the same title
  def find_by_title(self, title : str, excludeClosed : bool = False) -> Ticket | None:
    for ticket in self._tickets.values():
      if ticket.title.lower() == title.lower():
        #Exclude closed when true
        if not (excludeClosed and ticket.status == "closed"):
          return ticket
    return None

  #Attempts to get the key pair using the Idempotency Key
  def get_key(self, key : str) -> tuple[TicketCreate, Ticket] | None:
    return self._keys.get(key)

  #Saves the Idempotency Key  to hold the key pair
  def save_key(self, key : str, ticketC : TicketCreate, ticket : Ticket):
    self._keys[key] = (ticketC, ticket)

  def close(self, ticket_id: int) -> Ticket | None:
    ticket = self.get(ticket_id)
    if ticket:
      ticket.status = "closed"
    return ticket


#Tests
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