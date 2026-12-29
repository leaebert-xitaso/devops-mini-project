from fastapi import FastAPI                 # loads class FastAPI from library fastapi
                                            # fastapi is installed through requirement.txt
from fastapi.responses import RedirectResponse
import random

app = FastAPI()                             # creates the application object
                                            # stores it in the variable 'app'

@app.get("/", include_in_schema=False)      # main page: forward visitors to the /docs page
def root():
    return RedirectResponse(url="/docs")
  
@app.get("/health")                         # decorator: if someone sends a get-request to /health, execute the function below
def health():                               # to check if the app still runs
    return {"status": "ok"}


@app.get("/hello/{name}")                   # {name} is a parameter, i.e. placeholder. For /hello/Lea it would be name="Lea"
def hello(name: str):
    return {"message": f"Hallo {name}!"}

FACTS = [
    "The first computer bug was a real moth, found in 1947.",
    "Docker's logo is a whale called Moby Dock.",
    "Kubernetes comes from the Greek word for 'helmsman'.",
    "Netflix deploys code thousands of times per day.",
]


@app.get("/fact")                           # returns a random fun fact
def fact():
    return {"fact": random.choice(FACTS)}
