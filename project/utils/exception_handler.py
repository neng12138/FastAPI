""" 配置全局异常处理器 -- 出现异常时，处理异常信息，返回JSON格式的错误响应 """
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException, RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
import logging


# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI):
    """
    注册全局异常处理函数
    
    Args:
        app: FastAPI应用实例
    """
    
    # 处理HTTP异常
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        logger.error(f"HTTP异常: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"code": exc.status_code, "message": exc.detail}
        )
    
    # 处理请求验证异常
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        logger.error(f"请求验证异常: {exc.errors()}")
        return JSONResponse(
            status_code=422,
            content={"code": 422, "message": "请求参数验证失败", "details": exc.errors()}
        )
    
    # 处理数据库异常
    @app.exception_handler(SQLAlchemyError)
    async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
        logger.error(f"数据库异常: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={"code": 500, "message": "数据库操作失败", "details": str(exc)}
        )
    
    # 处理通用异常
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logger.error(f"未处理的异常: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={"code": 500, "message": "服务器内部错误", "details": str(exc)}
        )
