# demo.py - API-ni ozu qaldirir, endpointleri cagirir, datani gətirir
import threading, time, json
import requests, uvicorn
from api import app

server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=8000, log_level="warning"))
threading.Thread(target=server.run, daemon=True).start()
while not server.started:
    time.sleep(0.1)

B = "http://127.0.0.1:8000"


def show(title, r):
    print(f"\n{title}  ->  {r.status_code}")
    print(json.dumps(r.json(), ensure_ascii=True))


show("GET /", requests.get(B + "/"))
show("GET /items", requests.get(B + "/items"))
show("POST /items", requests.post(B + "/items", json={"name": "Klaviatura", "price": 60}))
show("GET /items/3", requests.get(B + "/items/3"))
show("GET /items/99 (yoxdur)", requests.get(B + "/items/99"))
show("GET /stats", requests.get(B + "/stats"))
show("DELETE /items/1", requests.delete(B + "/items/1"))
show("GET /stats", requests.get(B + "/stats"))

server.should_exit = True
time.sleep(0.5)
