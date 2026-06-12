""" Query -- 为查询参数进行限制（对接口传入的参数进行限制） """
# Query 和 Path 中的参数设置都是一样的
from fastapi import FastAPI, Query
import uvicorn


# 定义fastApi实例
app = FastAPI()


# Query -- ...: 必填
# Query -- gt/ge: 大于/大于等于
# Query -- lt/le: 小于/小于等于
# Query -- eq: 等于
# Query -- description: 接口描述，方便阅读
@app.get("/news/news_list")
async def get_news(
    skip: int = Query(..., lt=100, description="跳过的记录数"),
    limit: int = Query(10, gt=0, le=100, description="返回的记录数（默认值=10）")
    ):
    return {"skip": skip, "limit": limit}


# Query -- min_length: 最小长度
# Query -- max_length: 最大长度
# Query -- description: 接口描述，方便阅读
@app.get("/books")
async def get_books(
    book_type: str = Query("Python开发指南", min_length=5, max_length=255, description="图书类型长度必须在[5, 255]之间"),
    price: int = Query(..., ge=50, le=100, description="图书价格必须在[50, 100]之间"),
):
    return {"book_type": book_type, "price": price}



# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("06 查询参数限制:app", reload=True)
