""" Field -- 为请求体参数进行限制（对接口传入的参数进行限制） """
# Field、 Query 和 Path 中的参数设置都是一样的
from pydantic import BaseModel, Field
from fastapi import FastAPI
import uvicorn
from typing import Optional


# 定义fastApi实例
app = FastAPI()


# Field -- ...: 必填（非空）
# Field -- default: 默认值
# Field -- gt/ge: 大于/大于等于
# Field -- lt/le: 小于/小于等于
# Field -- eq: 等于
# Field -- min_length: 最小长度
# Field -- max_length: 最大长度
# Field -- description: 接口描述，方便阅读
# 1. 定义请求体参数的模型（子类） -- 用于接收请求体参数
class Book(BaseModel):
    title: str = Field(...,min_length=2, max_length=20, description="图书标题")
    author: str = Field(min_length=2, max_length=10, description="图书作者")
    publisher: Optional[str] = Field(default="黑马出版社", description="图书出版社")
    price: int = Field(...,gt=0, description="图书价格")

# 2. 定义路由 -- 使用定义好的请求体参数模型Book接受请求体参数 （POST）
@app.post("/book/register")
async def register(book: Book):
    return {"title": book.title, "author": book.author, "publisher": book.publisher, "price": book.price}



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("08 请求体参数限制:app", reload=True)
