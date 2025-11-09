from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import csv
import os

app = FastAPI()

class Item(BaseModel):
    id: int
    nome: str
    cognome: str
    codice_fiscale: str

CSV_FILE = "data.csv"

def read_csv():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_csv(data):
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'nome', 'cognome', 'codice_fiscale'])
        writer.writeheader()
        writer.writerows(data)

@app.post("/items/")
def create_item(item: Item):
    data = read_csv()
    data.append(item.dict())
    write_csv(data)
    return item

@app.get("/items/")
def get_items():
    return read_csv()

@app.get("/items/count")
def count_items():
    data = read_csv()
    return {"count": len(data)}

@app.get("/items/{id}")
def get_item(id: int):
    data = read_csv()
    for item in data:
        if int(item['id']) == id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.put("/items/{id}")
def update_item(id: int, item: Item):
    data = read_csv()
    for i, row in enumerate(data):
        if int(row['id']) == id:
            data[i] = item.dict()
            write_csv(data)
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{id}")
def delete_item(id: int):
    data = read_csv()
    data = [row for row in data if int(row['id']) != id]
    write_csv(data)
    return {"message": "Item deleted successfully"}