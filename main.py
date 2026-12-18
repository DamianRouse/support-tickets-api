from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import routes
from service import TicketNotFound, DuplicateTicket, KeyReused

app = FastAPI(title="Bookshop API")
app.include_router(routes.router)

# plug the /books endpoints into the app
ERROR_CODES = {TicketNotFound: 404, DuplicateTicket: 409, KeyReused: 422}
def handle_service_error(request: Request, error: Exception):
  return JSONResponse(status_code=ERROR_CODES[type(error)],
    content={"detail": str(error)})

for error_type in ERROR_CODES:
  app.add_exception_handler(error_type, handle_service_error)