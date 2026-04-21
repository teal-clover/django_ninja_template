from ninja import Router

router = Router()

@router.get("/ping")
def ping(request):
    """Health check endpoint."""
    return "pong"