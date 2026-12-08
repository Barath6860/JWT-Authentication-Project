from fastapi import FastAPI, HTTPException
from datetime import datetime, timedelta
from jose import JWTError,jwt

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
SECRET_KEY="mysecretkey_1234"

app=FastAPI()

def create_token(uname: str):
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"username": uname, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, ALGORITHM)


def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["username"]
    except JWTError:
        raise HTTPException(status_code=400, detail="Invalid token")

@app.post("/login")
def login(uname:str,password:str):
    if uname=="admin" and password=="1234":
        token=create_token(uname)
        return {"access token":token}
    return HTTPException(status_code=401,detail="Invalid username or password")

@app.get("/secure_data")
def sec_data(token:str):
    uname=verify_token(token)
    return {"Message": f"Hello {uname}, this is secure endpoint"}
