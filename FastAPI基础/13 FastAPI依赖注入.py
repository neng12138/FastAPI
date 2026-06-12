""" Depends 依赖注入 -- 用于在路由函数中注入其他依赖项 """
from fastapi import FastAPI, Query , Depends
import uvicorn


# 定义fastApi实例
app = FastAPI()


""" 参数限定： Path--路径参数   Query--查询参数   Field--请求体参数 """
# 定义依赖项（函数）-- 抽取重复的功能或数据
async def common_parameters(
    skip: int = Query(0, ge=0, description="跳过记录数"),
    limit: int = Query(10, le=60, description="每页记录数")
):
    return {"skip": skip, "limit": limit}


# api接口 - 依赖注入（Depends）
@app.get("/user/list")
async def users(
    user_id: int = Query(..., description="用户ID"),
    common_params: dict = Depends(common_parameters)    # 注入-代码复用
):
    return {
        "user_id": user_id,
        "page": common_params
    }

# api接口 - 依赖注入（Depends）
@app.get("/news/list")
async def news(
    news_id: int = Query(..., description="新闻ID"),
    common_params: dict = Depends(common_parameters)    # 注入-代码复用
):
    return {
        "news_id": news_id,
        "page": common_params
    }


# 运行fastApi实例
if __name__ == "__main__":
    # host -- 默认localhost
    # port -- 默认8000
    # reload -- 热更新
    uvicorn.run("13 FastAPI依赖注入:app", reload=True)
