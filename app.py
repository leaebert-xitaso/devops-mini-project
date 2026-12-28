from fastapi import FastAPI                 # loads class FastAPI from library fastapi
                                            # fastapi is installed through requirement.txt

app = FastAPI()                    # creates the application object
                                            # stores it in the variable 'app'


@app.get("/health")                         # decorator: if someone sends a get-request to /health, execute the function below
def health():                               # to check if the app still runs
    return {"status": "ok"}


@app.get("/hello/{name}")                   # {name} is a parameter, i.e. placeholder. For /hello/Lea it would be name="Lea"
def hello(name: str):
    return {"message": f"Hello {name}!"}
