""" pydantic.BaseModel -- 定义请求体参数的模型（基类） """
from pydantic import BaseModel
from fastapi import FastAPI
import uvicorn
from typing import Optional


# 定义fastApi实例
app = FastAPI()


# 1. 定义请求体参数的模型（子类） -- 用于接收请求体参数
class User(BaseModel):
    username: str
    password: str
    nickname: Optional[str] = None  # Optional -- 可选参数，默认值为None（可以不传）

# 2. 定义路由 -- 使用定义好的请求体参数模型User接受请求体参数 （POST）
@app.post("/user/register")
async def register(user: User):
    return {"username": user.username, "password": user.password, "nickname": user.nickname}



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("07 请求体参数:app", reload=True)
