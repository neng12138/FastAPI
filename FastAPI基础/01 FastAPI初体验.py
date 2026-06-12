""" FastAPI: 高性能的python Web框架 （类似于Flask） """
from fastapi import FastAPI
import uvicorn

# 定义fastApi实例
app = FastAPI()


# api接口定义（async -- 异步函数）
@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("01 FastAPI初体验:app", host="localhost", port=8000, reload=True)
