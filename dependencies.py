from fastapi import Depends
from typing import Annotated
from service import TicketService
from repository import TicketRepository

store = TicketRepository() # still created once, for the whole app

def get_repo() -> TicketRepository:
  return store

def get_service(repo : Annotated[TicketRepository, Depends(get_repo)]) -> TicketRepository:
  return TicketService(repo)

ServiceDep = Annotated[TicketService, Depends(get_service)]