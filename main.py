from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


class Character(BaseModel):
    id: str = "f9690c44-a3e2-434b-9471-630ee020f000"
    name: str
    level: int | None = 1
    char_class: str
    is_alive: bool

@app.post("/char")
def create_char(char_data: Character):
    try:
        with open(f"{char_data.id}.json", "w") as arquivo:
            obj_char = {
                "name": char_data.name,
                "level": char_data.level,
                "char_class": char_data.char_class,
                "is_alive": char_data.is_alive
            }
            
            json.dump(obj_char, arquivo)
        
        return {"status_code": 201, "char_id": char_data.id}
    except Exception as e:
        return {"status_code": 500, "error": str(e)}
    