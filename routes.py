from fastapi import APIRouter, FastAPI,status
from repository import TicketRepository
from models import Ticket
from service import TicketService

router = APIRouter(prefix="/tickets", tags=["tickets"])
store = TicketRepository()                       # ONE store for the whole app

@router.post("", response_model=Ticket, status_code=status.HTTP_201_CREATED)
def create_ticket(data: Ticket):
  service = TicketService(store)               
  return service.create(data) # a service using the shared store

@router.get("", response_model=list[Ticket])
def get_tickets():
  service = TicketService(store)      
  return service.list()

@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int):
  service = TicketService(store)
  return service.get(ticket_id)