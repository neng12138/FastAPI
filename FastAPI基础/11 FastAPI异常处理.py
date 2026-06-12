""" HTTPException -- FastAPI的异常处理 """
from fastapi import FastAPI, HTTPException
import uvicorn


# 定义fastApi实例
app = FastAPI()


# 定义新闻接口, 获取新闻详情
@app.get("/news")
async def news(id: int):
    my_news_list = [1, 2, 3, 4, 5, 6]   # 只有1-6条新闻存在
    # 检查id是否存在
    if id not in my_news_list:
        # HTTPException: 异常处理
        # 1. status_code -- http状态码
        # 2. detail -- 输出的异常信息
        raise HTTPException(status_code=404, detail="亲，你要找的新闻不存在哦！") # 抛出异常
    
    return { "id": id, "content": f"这个是第{id}条新闻" } # id存在则返回新闻详情



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("11 FastAPI异常处理:app", reload=True)
