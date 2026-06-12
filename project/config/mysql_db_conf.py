from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker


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

# 3. 数据库会话依赖 -- 异步会话（AsyncSession）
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

