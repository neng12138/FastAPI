""" fastapi.responses -- 设置接口的响应类型 """
from fastapi.responses import JSONResponse, HTMLResponse,FileResponse,StreamingResponse
from fastapi import FastAPI
import uvicorn


# 定义fastApi实例
app = FastAPI()


# 1. JSONResponse响应 -- 返回JSON格式的响应（默认）
@app.get("/hello")
async def hello():
    return {"msg": "你好， FastAPI!"}


# 2. HTMLResponse响应 -- 返回HTML格式的响应
@app.get("/html")
async def html():
    html_content = "<h1>你好， FastAPI!</h1>"
    return HTMLResponse(html_content)


# 3. FileResponse响应 -- 返回文件（图片、视频、音频、文本文件、pdf等文件）
@app.get("/file")
async def file():
    path = "./files/1.jpg"  # 要返回文件的文件路径
    return FileResponse(path)



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("09 响应类型:app", reload=True)
