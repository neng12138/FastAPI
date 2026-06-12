from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Index
from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional
""" Entity实体类 """


# 3. 创建Base类
Base = declarative_base()

# 4. 定义User模型 -- 数据库表模型
class User(Base):
    __tablename__ = "users"  # 表名
    # 定义表的字段
    id: int = Column(Integer, primary_key=True, index=True, comment="用户ID")
    username: str = Column(String(50), unique=True, index=True, nullable=False, comment="用户名")
    password: str = Column(String(100), nullable=False, comment="密码")
    gender: str = Column(String(1), nullable=True, comment="性别")
    salary: int = Column(Integer, nullable=True, comment="工资")
    created_at: datetime = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at: datetime = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")



# 7. 定义请求体模型
# 如果后端用户名为user_name，数据库用户名为userName，则可以在此处设置别名 alias="userName"
class UserCreate(BaseModel):
    username: str = Field(..., description="用户名")
    # user_name: str = Field(..., description="用户名", alias="userName") # 定义别名
    password: str = Field(..., description="密码")
    gender: str = Field("男", description="性别")
    salary: int = Field(0, description="工资")

class UserUpdate(BaseModel):
    id: int = Field(..., description="用户ID")
    username: str = Field(..., description="新用户名")
    password: Optional[str] = Field(None, description="新密码")
    salary: Optional[int] = Field(None, description="新工资")

class UserDelete(BaseModel):
    id: int = Field(..., description="用户ID")

class AIChat(BaseModel):
    question: str = Field(..., description="用户问题")


"""
    BaseModel -- 请求体数据模型类
    常用方法：
      1. BaseModel().model_dump() -> 将模型实例转换为字典、JSON格式
      2. BaseModel().model_validate(item) -> 将itemORM对象中的数据注入到此模型实例中

    model_validate()使用条件：
    配置项：
        model_config = {
            "from_attributes": True,     # 允许从属性中赋值（注入ORM对象中的数据）
        }
"""

