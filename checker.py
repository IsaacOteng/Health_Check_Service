
import httpx

async def check_services():
    # The three endpoints to be chekced
    urls = [
        "https://finalocs.com/",
        "https://www.reactcomponents.com/?type=components",
        "https://dev.to/"
    ]
    results = {}
    async with httpx.AsyncClient() as client:
        for url in urls:
            try:
                resp = await client.get(url, timeout=5.0)
                results[url] = resp.status_code
            except Exception as e:
                results[url] = str(e)
    return results
