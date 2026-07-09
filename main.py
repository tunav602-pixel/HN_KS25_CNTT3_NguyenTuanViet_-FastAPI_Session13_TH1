from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from database import get_db
from sqlalchemy import text
from dish_services import create_menu_dished_services, get_menu_services, get_menu_id_services, put_menu_id_services,delete_dished_services
from schema import CreateMenu, UpdateMenu

app = FastAPI()

@app.get("/test_dishing")
def get_connecting_db(db : Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {
        "message": "Thành công"
    }

@app.post("/menu-items")
def post_dished(new_data: CreateMenu ,request: Request, db: Session = Depends(get_db)):
    item = create_menu_dished_services(request, db , new_data)
    return item

@app.get("/menu_item")
def get_menu(request: Request, db: Session = Depends(get_db)):
    item = get_menu_services(request, db)
    return item

@app.get("/menu_items/{item_id}")
def get_menu_id(item_id: int , request: Request, db: Session = Depends(get_db)):
    item = get_menu_id_services(item_id, request, db)
    return item

@app.put("/menu_items/{item_id}")
def put_menu(item_id: int, data : UpdateMenu  , request: Request, db: Session = Depends(get_db)):
    item = put_menu_id_services(item_id, data, request, db)
    return item

@app.delete("/menu_items/{item_id}")
def delete_menu(item_id: int , request: Request, db: Session = Depends(get_db)):
    item = delete_dished_services(item_id, request, db)
    return item