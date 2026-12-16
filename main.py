from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from fastapi import HTTPException

app=FastAPI()

class User(BaseModel):
    name:str
    email:str
    phone:str
    age:int


@app.post("/users")
def create_user(user:User):
   return {"message": f"تم إنشاء المستخدم {user.name} بنجاح", "user": user}



@app.get("/items/{item_id}")
def read_item(item_id:int):
    return{"item_id":item_id,"message":f"you want the nummber {item_id}"}



@app.get("/slow_task")
async def slow_task():
    await asyncio.sleep(3)
    return{"message":"timeout"}



fake_items_db={"item1": "لابتوب", "item2": "هاتف ذكي"}


@app.get("/inventory/{item_id}")
async def get_item_from_inventory(item_id:str):
    if item_id not in fake_items_db:
        raise HTTPException (status_code=404 , detail="عذراً، هذا العنصر غير موجود في المخزون")
    return {"item_id":item_id ,"item_name":fake_items_db[item_id]}