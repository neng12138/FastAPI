from fastapi import FastAPI
import uvicorn

# 定义fastApi实例
app = FastAPI()


# “/book/{id}”  --  路由路径参数（GET）
# 1. 使用相同的参数名接收路径参数
# 2. 可以在请求参数中使用类型标注来指定参数的类型，默认是字符串
@app.get("/book/{id}")
async def get_book(id: int):
    return {"id": id, "msg": f"请收好，这是你要的第{id}本图书"}


@app.get("/user/{name}")
async def get_user_name(name: str):
    return {"name": name, "msg": f"你好啊，{name}！"}


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("03 请求路径参数:app", reload=True)
