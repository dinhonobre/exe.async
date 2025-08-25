import asyncio
import httpx
from time import sleep
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(r)

def http_call_sync():
    for num in range(1, 6):
        sleep(1)  # agora funciona
        print(num)
    r = httpx.get("https://httpbin.org/")
    print(r)

async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")

def sync_view(request):
    http_call_sync()
    return HttpResponse("Blocking HTTP request")

#Exercício
async def contador_view(request):
    output = ""
    for i in range(1, 6):
        output += f"{i}\n"
        await asyncio.sleep(1)  # pausa assíncrona
    return HttpResponse(f"<pre>{output}</pre>")

from django.http import StreamingHttpResponse

async def contador_stream_view(request):
    async def generator():
        for i in range(1, 6):
            yield f"{i}\n"
            await asyncio.sleep(1)
    return StreamingHttpResponse(generator(), content_type='text/plain')
