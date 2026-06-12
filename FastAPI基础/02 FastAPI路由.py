from fastapi import FastAPI
import uvicorn

# 定义fastApi实例
app = FastAPI()


# api接口定义（async -- 异步函数）
# 1. @app  --  fastApi实例对象
# 2. .get()  --  http请求方法
# 3. "/"  --  路由路径
@app.get("/hello")
async def hello():      # 处理函数（异步函数效率高，尽量使用异步函数）
    return {"msg": "你好， FastAPI!"}


@app.get("/user/hello")
async def user_hello():
    return {"msg": "我正在学习 FastAPI!"}


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("02 FastAPI路由:app", host="localhost", port=8000, reload=True)
