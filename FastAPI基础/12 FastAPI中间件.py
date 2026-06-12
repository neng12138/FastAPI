from fastapi import FastAPI
import uvicorn

# 定义fastApi实例
app = FastAPI()


# @app.middleware("http") -- 设置http请求中间件（装饰器）
# 1. request -- 请求对象
# 2. call_next -- 调用下一个中间件或路由对象，用于继续处理请求
@app.middleware("http")
async def middleware1(request, call_next):
    print("middleware1 拦截http请求，处理请求")
    response = await call_next(request)     # 放开请求，继续处理
    print("middleware1 拦截http响应，返回响应")
    return response  # 返回处理后的响应

# 如果有多个中间件，写在下面的中间件会优先执行（自下而上）
@app.middleware("http")
async def middleware2(request, call_next):
    print("middleware2 拦截http请求，处理请求")
    response = await call_next(request)     # 放开请求，继续处理
    print("middleware2 拦截http响应，返回响应")
    return response  # 返回处理后的响应



# 接口定义
@app.get("/hello")
async def hello():
    return {"msg": "你好， FastAPI!"}


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("12 FastAPI中间件:app", reload=True)
