from fastapi import FastAPI
import uvicorn


# 定义fastApi实例
app = FastAPI()


# 查询参数（Query Parameters） -- 接收请求参数（GET）
# 1. 使用相同的参数名接收传入参数
# 2. 可以在请求参数中使用类型标注来指定参数的类型，默认是字符串
# 查询新闻 ->  skip: 跳过的记录数      limit: 返回的记录数（默认值=10）
@app.get("/news/news_list")
async def get_news(skip: int, limit: int = 10):
    return {"skip": skip, "limit": limit}



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("05 查询参数:app", reload=True)
