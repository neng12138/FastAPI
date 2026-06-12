from pydantic import BaseModel
from fastapi import FastAPI
import uvicorn


# 定义fastApi实例
app = FastAPI()


# 定义新闻模型
class News(BaseModel):
    id: int
    title: str
    content: str

# 定义新闻接口
""" response_model -- 返回指定的模型数据（限定接口返回的响应数据） """
@app.get("/news/{id}", response_model=News)
async def news(id: int):
    # 此时返回的数据必须符合News模型的格式
    return {        
        "id": id,
        "title": f"这个是第{id}条新闻",
        "content": f"我现在在学习FastAPI框架"
    }


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("10 限制响应的返回:app", reload=True)
