""" Path -- 为路径参数进行限制（对接口传入的参数进行限制） """
from fastapi import FastAPI, Path
import uvicorn


# 定义fastApi实例
app = FastAPI()


# Path -- ...: 必填
# Path -- gt/ge: 大于/大于等于
# Path -- lt/le: 小于/小于等于
# Path -- eq: 等于
# Path -- description: 接口描述，方便阅读
@app.get("/book/{id}")
async def get_book(
    id: int = Path(..., gt=0, lt=100, description="图书ID的范围在(0, 100)之间")
    ):
    return {"id": id, "msg": f"请收好，这是你要的第{id}本图书"}


# Path -- min_length: 最小长度
# Path -- max_length: 最大长度
# Path -- description: 接口描述，方便阅读
@app.get("/user/{name}")
async def get_user_name(
    name: str = Path(..., min_length=2, max_length=10, description="用户名长度必须在[2, 10]之间")
    ):
    return {"name": name, "msg": f"你好啊，{name}！"}



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("04 请求路径参数限制:app", reload=True)
