import sys, os
# 添加项目根目录到sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends  # APIRouter -- 路由模块，用于定义API接口
from project.config.mysql_db_conf import get_db  # 导入数据库会话
# 导入CRUD函数
from project.crud.user import delete_user_crud, update_user_crud, create_user_crud, get_all_users_crud, get_user_by_id_crud
from project.models.user import UserDelete, UserUpdate,UserCreate  # 导入请求体模型类
# 导入响应模型类
from project.models.response_result import Result  
""" Controller类 """


# 6. 创建路由实例
router = APIRouter(prefix="/api/users", tags=["user"])


# 8. 定义API接口
# 数据库删除 - 删除用户记录
@router.delete("/delete")
async def delete_user(user: UserDelete, db: AsyncSession = Depends(get_db)):
    """删除用户记录"""
    # 调用CRUD函数
    result = await delete_user_crud(user, db)
    return Result.success(msg=result)

# 数据库新增 - 新增用户记录
@router.post("/create")
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """新增用户记录"""
    # 调用CRUD函数
    result = await create_user_crud(user, db)
    return Result.success_data(data=result, msg="新增用户成功")

# 数据库查询 - 查询所有用户（redis）
@router.get("/list")
async def get_all_users(db: AsyncSession = Depends(get_db)):
    """查询所有用户数据"""
    users = await get_all_users_crud(db)
    return Result.success_data(data=users, msg="查询所有用户成功")

# 数据库查询 - 根据用户ID查询用户数据（redis）
@router.get("/{user_id}")
async def get_user_by_id(user_id: int, db: AsyncSession = Depends(get_db)):
    """根据用户ID查询用户数据"""
    user = await get_user_by_id_crud(user_id, db)
    if user:
        return Result.success_data(data=user, msg="查询用户成功")
    return Result.error(msg="用户不存在")

# 数据库更新 - 更新用户记录
@router.put("/update")
async def update_user(user: UserUpdate, db: AsyncSession = Depends(get_db)):
    """更新用户记录"""
    # 调用CRUD函数更新用户记录
    result = await update_user_crud(user, db)
    return Result.success_data(data=result, msg="更新用户成功")

