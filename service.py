from repository import TicketRepository
from models import Ticket, TicketCreate

#Exceptions
class TicketNotFound(Exception):
  def __init__(self, message = "Ticket Not Found"):
    super().__init__(message)

class DuplicateTicket(Exception):
  def __init__(self, message = "Duplicate Ticket"):
    super().__init__(message)

class KeyReused(Exception):
  def __init__(self, message = "This key was used with a different Ticket"):
    super().__init__(message)


#Classes
class TicketService:
  #Constructs TicketService
  def __init__(self, repo : TicketRepository):
    self.rep = repo

  #Checks to make sure a Ticket can be made using a TicketCreate
  def create(self, ticketC: TicketCreate, key:str | None = None) -> Ticket:
    #Makes sure this is only accessed one at a time
    with self.rep.lock:
      #Do this logic if using a key
      if key is not None:
        #attempt to find existing data the uses this key
        saved = self.rep.get_key(key)

        #data found
        if saved is not None:
          first_data, first_ticket = saved
          #Disallowing using the same key with a different new ticket
          if first_data != ticketC: 
            raise KeyReused()
          #Just return the same ticket from before to not make a duplicate
          return first_ticket

      #Check for duplicates without using keys
      ticket_by_email = self.rep.find_by_email(ticketC.customer_email)
      ticket_by_title = self.rep.find_by_title(ticketC.title, True)
      if ticket_by_email is not None and ticket_by_email == ticket_by_title:
        raise DuplicateTicket()

      #Add the TicketCreate into the rep ("making a Ticket")
      ticket = self.rep.add(ticketC)

      #The new ticket should use the key if it was given one
      if key is not None:
        self.rep.save_key(key, ticketC, ticket)
      return ticket

  #This retrieves the ticket from the rep its id
  def get(self, ticket_id: int) -> Ticket:
    ticket = self.rep.get(ticket_id)
    if ticket is None:
      raise TicketNotFound()
    return ticket

  #Retrieves the list if status is None (all valid statuses), open, or closed
  def list(self, status : bool | None):
    #no other status is allowed
    if status != None and status != "open" and status != "closed":
      raise KeyReused("Status can allow by open or closed")
    return self.rep.list_all(status)
      

  #This retrieves the list from the rep and prints it
  def print_list(self, statusBool : bool = False):
    theList = self.rep.list_all()
    if statusBool:
      for t in theList:
        print(f"title = {t.title}, description = {t.description}, priority = {t.priority}, customer_email = {t.customer_email}, id = {t.id}, status = {t.status}, created_at = {t.created_at}")
    else:
      for t in theList:
        print(f"title = {t.title}, description = {t.description}, priority = {t.priority}, customer_email = {t.customer_email}, id = {t.id}, created_at = {t.created_at}")

  #This replaces the contents of an existing ticket
  def replace(self, ticket_id: int, data : TicketCreate) -> Ticket | None:
    #Find the ticket in the rep
    ticket = self.rep.get(ticket_id)
    if ticket is None:
      raise TicketNotFound()

    #Cannot replace closed tickets
    if ticket.status == "closed":
      raise DuplicateTicket("Cannot replace a closed ticket.") 

    #Check whether changing the ticket will result in a duplicate
    ticket_by_email = self.rep.find_by_email(data.customer_email)
    ticket_by_title = self.rep.find_by_title(data.title, True)
    if ticket_by_email is not None and ticket_by_email == ticket_by_title:
      raise DuplicateTicket()

    #replace info inside
    ticket.title = data.title
    ticket.description = data.description
    ticket.priority = data.priority
    ticket.customer_email = data.customer_email
    
    return ticket

  #This tells the rep to close a ticket with this id
  def close(self, ticket_id: int):
    return self.rep.close(ticket_id)

  #This tells the rep to delete a ticket with this id
  def delete(self, ticket_id: int):
    ticket = self.rep.get(ticket_id)
    if ticket:
      #Only allowed to delete closed tickets
      if ticket.status != "closed":
        raise DuplicateTicket("Only closed tickets can be deleted.")
      self.rep.delete(ticket_id)
      

#Tests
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