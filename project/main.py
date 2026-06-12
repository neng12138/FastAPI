import sys, os
# 添加项目根目录到sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI     # 用于创建FastAPI应用实例
import uvicorn
""" Application启动类 """


# 接口实现流程
# 1. 模块化路由 -> API接口规范文档
# 2. 定义模型类 -> 数据库设计文档    （springBoot中的Entity实体类）
# 3. 在crud文件夹中创建文件，封装操作数据库的函数    （springBoot中的Service类+Mapper接口）
# 4. 在routers路由模块中调用crud函数，实现接口功能    （springBoot中的Controller类）
# 5. 主程序中注册路由，启动FastAPI应用    （springBoot中的Application启动类）


# 创建FastAPI实例
""" APIRouter -- 设计API接口      FastAPI -- 开启后端接口服务 """
app = FastAPI()


""" 跨域配置 """
# 跨域 -- 协议、域名、端口有一者不同则跨域，前端便不能访问后端接口
from fastapi.middleware.cors import CORSMiddleware
# 牢记： 业务上线后allow_origins源需要指定，不能使用*表示所有来源访问，否则服务器很容易崩溃
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # 允许所有来源访问
    allow_credentials=True,    # 允许携带凭证（如Cookie）
    allow_methods=["*"],     # 允许所有HTTP方法
    allow_headers=["*"],     # 允许所有请求头
)


""" Result 模型类 -- 统一响应结果模型 """
from project.models.response_result import Result   # 导入Result模型类，用于封装响应结果
# 定义根路由（测试）
@app.get("/")
def read_root():
    # return Result.success(msg="Hello World")
    # return Result.error(code=404, msg="Not Found")
    return Result.success_data(data={"info": "Hello World"}, msg="Success")


""" 注册路由 - 模块化路由 """
from project.routers.user import router as user_router  # 导入路由模块 - APIRouter
# 注册路由 - 将接口抽取到路由模块中（模块化路由）
app.include_router(user_router)
# 注册AI路由
from project.routers.ai import router as ai_router
app.include_router(ai_router)


""" 配置全局异常处理器 """
from project.utils.exception_handler import register_exception_handlers
# 注册全局异常处理函数
register_exception_handlers(app)    



if __name__ == "__main__":
    """
        假设你的IP为：192.168.1.100
        1. 测试Demo -- host=127.0.0.1  访问地址：http://127.0.0.1:8000
        2. 项目上线 -- host=0.0.0.0  访问地址：http://192.168.1.100:8000
    """
    # 启动FastAPI应用（后端服务）
    uvicorn.run("project.main:app", host="localhost", port=8000, reload=True)


