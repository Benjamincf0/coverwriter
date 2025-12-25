from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/coverletters")
def read_coverletters():
    return {"message": "Hello World"}


@app.get("/coverletters/{letter_id}")
def read_coverletter(letter_id: int, q: str = None):
    return {"message": f"Hello World {letter_id}"}


@app.post("/coverletters")
def create_coverletter(letter: str):
    return {"message": f"Hello World {letter}"}


@app.put("/coverletters/{letter_id}")
def update_coverletter(letter_id: int, letter: str):
    return {"message": f"Hello World {letter_id} {letter}"}


@app.delete("/coverletters/{letter_id}")
def delete_coverletter(letter_id: int):
    return {"message": f"Hello World {letter_id}"}
