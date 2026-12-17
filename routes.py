from fastapi import APIRouter,status
from models import Ticket
from dependencies import ServiceDep

router = APIRouter(prefix="/tickets", tags=["tickets"])
                      # ONE store for the whole app

@router.post("", response_model=Ticket, status_code=status.HTTP_201_CREATED)
def create_ticket(data: Ticket, service : ServiceDep):           
  return service.create(data) # a service using the shared store

@router.get("", response_model=list[Ticket])
def get_tickets(service : ServiceDep):    
  return service.list()

@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int, service : ServiceDep):
  return service.get(ticket_id)