Health Check Service

A minimal FastAPI-based health check dashboard that checks three endpoints and shows their status via `/health`.

**What this project contains**
- `app.py`: FastAPI application that includes the health router.
- `routes/health.py`: Renders an HTML dashboard at `/health` showing an overall status and per-endpoint health.
- `checker.py`: Asynchronous checker that performs HTTP GETs to three configured endpoints and returns a dict of results.
- `templates/health.html`: Simple Jinja2 dashboard template.

**How to run (dev)**
- Create and activate your virtual environment, then install dependencies you use for the project (FastAPI, Uvicorn, httpx, Jinja2):


Open http://127.0.0.1:8000/health in a browser to view the dashboard.

**Notes on metrics and the optional metrics worker**
- The app currently serves a human-readable HTML dashboard at `/health`. That satisfies a basic monitoring UI requirement 

**Brief analysis on what happens when one service goes down**
- During each request to `/health`, the app calls `check_services()` which sends HTTP GETs to the three endpoints.
- If a single service returns a non-2xx status or raises an exception, the dashboard will:
  - Mark that endpoint as `Unhealthy`.
  - Set the overall status to `DEGRADED`.
  - Present the failure in red on the HTML page for operator visibility.

Limitations of this approach:
- Checks run on every incoming request, so a single slow/failed endpoint increases latency for users of `/health` and can add load to the external services.

- Maching Alerting is not implemented yet


**How you'd detect and alert in production **
- I will move checks and run periodic probes like every 15–30s in a background worker and cache the latest results.
- Expose metrics in Prometheus format
- Send alerts to an on-call channel like Slack with  details 
