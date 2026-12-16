import asyncio
from repository import TicketRepository
from models import Ticket, TicketCreate

class TicketNotFound(Exception):
  def __init__(self, message = "Ticket Not Found"):
    super().__init__(message)

class DuplicateTicket(Exception):
  def __init__(self, message = "Duplicate Ticket"):
    super().__init__(message)

class TicketService:
  def __init__(self, repo : TicketRepository):
    self.rep = repo

  def create(self, ticketC: TicketCreate) -> Ticket:
    with self.rep.lock:
      ticket_by_email = self.rep.find_by_email(ticketC.customer_email)
      ticket_by_title = self.rep.find_by_title(ticketC.title)

      if ticket_by_email is not None and ticket_by_email == ticket_by_title:
        raise DuplicateTicket()
      return self.rep.add(ticketC)

  def get(self, ticket_id: int) -> Ticket:
    ticket = self.rep.get(ticket_id)
    if ticket is None:
      raise TicketNotFound()
    return ticket

  def list(self, statusBool : bool = False):
    theList = self.rep.list_all()
    if statusBool:
      for t in theList:
        print(f"title = {t.title}, description = {t.description}, priority = {t.priority}, customer_email = {t.customer_email}, id = {t.id}, status = {t.status}, created_at = {t.created_at}")
    else:
      for t in theList:
        print(f"title = {t.title}, description = {t.description}, priority = {t.priority}, customer_email = {t.customer_email}, id = {t.id}, created_at = {t.created_at}")


def ServiceTest():
  example = TicketCreate(
    title="adad",
    description="vfvf",
    priority="low",
    customer_email="yes@example.com"
  )

  TR = TicketRepository()
  Ser = TicketService(TR)

  Ser.create(example)
  Ser.get(1)
  Ser.list()
  Ser.list(True)




if __name__ == "__main__":
  ServiceTest()