""" API统一响应结果模型 """
from typing import Any, Optional
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse



class Result(BaseModel):
    """
    统一响应结果模型
    Attributes:
        code: 状态码
        msg: 响应消息
        data: 响应数据
    """
    code: int = Field(default=200, description="状态码")
    msg: str = Field(default="success", description="响应消息")
    # Optional类型，表示data可以为None -- 不传data
    data: Optional[Any] = Field(default=None, description="响应数据")


    @classmethod
    def success(cls, msg: str = "success") -> "Result":
        """
        成功响应

        Args:
            msg: 响应消息
        Returns:
            Result: 成功响应结果
        """
        # cls 是当前类本身，用于创建实例
        return JSONResponse(content=cls(code=200, msg=msg, data=None).model_dump(), status_code=200)

    @classmethod
    def error(cls, code: int = 500, msg: str = "error") -> "Result":
        """
        失败响应

        Args:
            code: 状态码
            msg: 错误消息
        Returns:
            Result: 失败响应结果
        """
        # cls 是当前类本身，用于创建实例
        return JSONResponse(content=cls(code=code, msg=msg, data=None).model_dump(), status_code=code)

    @classmethod
    def success_data(cls, data: Any, msg: str = "success") -> "Result":
        """
        成功响应（带数据）

        Args:
            data: 响应数据
            msg: 响应消息
        Returns:
            Result: 成功响应结果
        """
        import datetime
        # 处理ORM对象和特殊类型，将其转换为可序列化的类型
        def convert_to_serializable(obj):
            """转换对象为可序列化的类型"""
            if hasattr(obj, "__dict__"):
                # 处理单个ORM对象
                return {k: convert_to_serializable(v) for k, v in obj.__dict__.items() if not k.startswith("_")}
            elif isinstance(obj, list):
                # 处理列表
                return [convert_to_serializable(item) for item in obj]
            elif isinstance(obj, datetime.datetime):
                # 处理datetime类型
                return obj.isoformat()
            elif isinstance(obj, datetime.date):
                # 处理date类型
                return obj.isoformat()
            elif isinstance(obj, datetime.time):
                # 处理time类型
                return obj.isoformat()
            return obj
        
        # 转换数据
        converted_data = convert_to_serializable(data)
        # cls 是当前类本身，用于创建实例
        return JSONResponse(content=cls(code=200, msg=msg, data=converted_data).model_dump(), status_code=200)


if __name__ == "__main__":
    # 成功响应（无数据）
    print(Result.success(msg="操作成功"))

    # 失败响应
    print(Result.error(code=500, msg="服务器内部错误"))

    # 成功响应（带数据）
    user_info = {"id": 1, "name": "张三", "email": "zhangsan@example.com"}
    print(Result.success_data(data=user_info, msg="获取用户成功"))
