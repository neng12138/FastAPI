from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, DateTime, select
from datetime import datetime
from fastapi import FastAPI, Depends, Query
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


# 7. 定义API接口
# 分页查询 select().offset().limit()
# offset() --  从第n条记录开始查询（跳过的记录数）
# limit() -- 查询n条记录（每页的记录数）
@app.get("/users/page_list")
async def get_page_list(
    page: int = Query(1, gt=0, description="页码"),
    page_size: int = Query(2, gt=0, description="每页记录数"),
    db: AsyncSession = Depends(get_db)
):
    """分页查询用户列表"""
    # 分页查询用户列表
    skip = (page - 1) * page_size   # (页码 - 1) * 每页记录数
    result = await db.execute(select(User).offset(skip).limit(page_size))
    # # 按工资降序排序分页查询
    # result = await db.execute(select(User).order_by(User.salary.desc()).offset(skip).limit(page_size))
    page_list = result.scalars().all()  # 提取当前页的所有记录
    if page_list:
        return page_list
    return []    # 如果没有记录，返回空列表
    

if __name__ == "__main__":
    # 启动FastAPI应用
    uvicorn.run("06 ORM数据库分页查询:app", host="localhost", port=8000, reload=True)
