from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from checker import check_services  

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/health", response_class=HTMLResponse)
async def health(request: Request):
    results = await check_services()
    components = {}
    all_ok = True
    for name, val in results.items():
        if isinstance(val, int) and 200 <= val < 300:
            components[name] = "Healthy"
        else:
            components[name] = "Unhealthy"
            all_ok = False
    status = "HEALTHY" if all_ok else "DEGRADED"
    return templates.TemplateResponse("health.html", {
        "request": request,
        "status": status,
        "components": components
    })
