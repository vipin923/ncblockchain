from Client.account import Account
from fastapi import FastAPI




app = FastAPI()






@app.post("/secretkey")
def get_key():
    return Account().create_key()