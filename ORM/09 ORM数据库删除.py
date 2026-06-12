from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, DateTime, select, delete
from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
import uvicorn


# 1. 创建异步数据库引擎
ASYNC_DATABASES_URL = "mysql+aiomysql://root:123456@localhost:3306/fastapi_db?charset=utf8"
async_engine = create_async_engine(
    ASYNC_DATABASES_URL,
    echo=True,      # 输出SQL日志
    pool_size=10,      # 设置连接池活跃的连接数
    max_overflow=20     # 允许额外的连接数
)

# 2. 创建会话工厂
AsyncSessionLocal = sessionmaker(
    async_engine,
    class_=AsyncSession,    # 使用异步会话
    expire_on_commit=False   # 会话在提交后不会过期
)

# 3. 创建Base类
Base = declarative_base()

# 4. 定义User模型
class User(Base):
    __tablename__ = "users"  # 表名
    # 定义表的字段
    id = Column(Integer, primary_key=True, index=True, comment="用户ID")
    username = Column(String(50), unique=True, index=True, nullable=False, comment="用户名")
    password = Column(String(100), nullable=False, comment="密码")
    gender = Column(String(1), nullable=True, comment="性别")
    salary = Column(Integer, nullable=True, comment="工资")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

# 5. 数据库会话依赖
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()  # 提交事务
        except Exception as e:
            await session.rollback()  # 回滚事务
            raise e
        finally:
            await session.close()    # 关闭会话


# 6. 创建FastAPI实例
app = FastAPI()


# 7. 定义请求体模型
class UserDelete(BaseModel):
    id: int = Field(..., description="用户ID")

# 8. 定义API接口
# 数据库删除 - 删除用户记录
@app.delete("/users/delete")
async def delete_user(user: UserDelete, db: AsyncSession = Depends(get_db)):
    """删除用户记录"""
    # 查询用户记录
    result = await db.execute(select(User).where(User.id == user.id))
    db_user = result.scalar_one_or_none()
    if not db_user:     # 用户不存在，抛出异常
        raise HTTPException(status_code=404, detail="Error: User not found")
    
    # 2. 删除用户记录
    await db.delete(db_user)
    
    # 3. 提交到数据库
    await db.commit()
    return {"code": 200, "msg": "User deleted successfully"}


# 数据库删除 - 删除用户记录（方式二）
@app.delete("/users/delete")
async def delete_user(user: UserDelete, db: AsyncSession = Depends(get_db)):
    """删除用户记录"""
    # 1. 删除用户记录
    result = await db.execute(delete(User).where(User.id == user.id))
    if result.rowcount == 0:     # 删除失败，抛出异常
        raise HTTPException(status_code=404, detail="Error: Delete failed")
    
    # 2. 提交到数据库
    await db.commit()   # 提交删除
    return {"code": 200, "msg": "User deleted successfully"}



if __name__ == "__main__":
    # 启动FastAPI应用
    uvicorn.run("09 ORM数据库删除:app", host="localhost", port=8000, reload=True)
