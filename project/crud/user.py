import sys, os
# 添加项目根目录到sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

""" Service类 + Mapper接口 """
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from fastapi import HTTPException
from project.models.user import User    # 导入User表模型类
from project.models.user import UserDelete, UserCreate, UserUpdate    # 导入请求体模型类
# 导入缓存函数
from project.utils.redis_cache import get_user_from_cache, set_user_to_cache, get_all_users_from_cache, set_all_users_to_cache
# 导入JSON编码器
from fastapi.encoders import jsonable_encoder


# 8. 定义API接口调用函数
# 数据库删除 - 删除用户记录
async def delete_user_crud(user: UserDelete, db: AsyncSession):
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
    return "用户删除成功"

# 数据库新增 - 新增用户记录
async def create_user_crud(user: UserCreate, db: AsyncSession):
    """新增用户记录"""
    # ORM对象 -> add -> commit
    user_obj = User(**user.__dict__)    # 创建用户实例
    db.add(user_obj)    # 添加到数据库
    await db.commit()   # 等待提交
    await db.refresh(user_obj)  # 刷新实例，获取新增记录的ID
    return {"user_id": user_obj.id}


# # 数据库查询 - 查询所有用户 - 不使用缓存
# async def get_all_users_crud(db: AsyncSession):
#     """查询所有用户数据"""
#     result = await db.execute(select(User)) # 查询所有用户
#     # ORM对象 - [User, User, ...]
#     users = result.scalars().all()  # 提取所有用户（获取所有记录）
#     users = [jsonable_encoder(user) for user in users]  # [dict, dict, ...]
#     return users

# # 数据库查询 - 根据用户ID查询用户数据 - 不使用缓存
# async def get_user_by_id_crud(user_id: int, db: AsyncSession):
#     """根据用户ID查询用户数据"""   
#     result = await db.execute(select(User).where(User.id == user_id)) # 根据ID查询用户
#     # ORM对象 - User
#     user = result.scalar_one_or_none()  # 提取用户（获取一条记录）
#     if user:
#         user = jsonable_encoder(user)  # dict
#         return user
#     return None   # 用户不存在

# 数据库查询 - 查询所有用户（redis）
async def get_all_users_crud(db: AsyncSession) -> list[dict]:
    """查询所有用户数据"""
    # 从缓存中获取所有用户
    users = await get_all_users_from_cache()
    if users:
        print("="*20,"从redis缓存中获取所有用户","="*20)
        # [dict, dict, ...]
        return users
    
    # 如果缓存中没有，从数据库中查询
    result = await db.execute(select(User)) # 查询所有用户
    # ORM对象 - [User, User, ...]
    users = result.scalars().all()  # 提取所有用户（获取所有记录）

    if users:
        users = [jsonable_encoder(user) for user in users]
        # [dict, dict, ...]
        flag = await set_all_users_to_cache(users)
        # 缓存设置失败，则抛出异常
        if not flag:
            raise HTTPException(status_code=500, detail="[redis_all_users] redis缓存设置失败")
        print("="*20,"将所有用户缓存到redis缓存中","="*20)
    return users
    
# 数据库查询 - 根据用户ID查询用户数据（redis）
async def get_user_by_id_crud(user_id: int, db: AsyncSession) -> dict:
    """根据用户ID查询用户数据"""
    # 从缓存中获取用户
    user = await get_user_from_cache(user_id)
    if user:
        print("="*20,"从redis缓存中获取用户","="*20)
        return user # dict
    
    # 如果缓存中没有，从数据库中查询
    result = await db.execute(select(User).where(User.id == user_id)) # 根据ID查询用户
    # ORM对象 - User
    user = result.scalar_one_or_none()  # 提取用户（获取一条记录）
    
    if user:
        user = jsonable_encoder(user)
        # dict
        flag = await set_user_to_cache(user_id, user)
        # 缓存设置失败，则抛出异常
        if not flag:
            raise HTTPException(status_code=500, detail="[redis_user] redis缓存设置失败")
        print("="*20,"将用户缓存到redis缓存中","="*20)
        return user
    return None   # 用户不存在


# 数据库更新 - 更新用户记录
async def update_user_crud(user: UserUpdate, db: AsyncSession):
    """更新用户记录"""
    # 1. 更新用户记录
    result = await db.execute(update(User).where(User.id == user.id).values(
        # 排除未设置的字段，只更新有值的字段
        **user.model_dump(exclude_unset=True, exclude_none=True)
        ))
    if result.rowcount == 0:     # 修改失败，抛出异常
        raise HTTPException(status_code=404, detail="Error: Update failed")
    await db.commit()   # 提交更新
    # 2. 查询用户记录
    db_user = await get_user_by_id_crud(user.id, db)
    # 3. 返回更新后的用户记录
    return db_user


