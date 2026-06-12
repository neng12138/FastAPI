import sys, os
# 添加项目根目录到sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 导入Redis缓存配置
from project.config.redis_cache_conf import get_cache,get_json_cache, set_cache
from typing import Optional
""" Redis缓存工具类 """


# 从缓存中获取所有用户 - 键名：redis_all_users
async def get_all_users_from_cache() -> Optional[list[dict]]:
    """
    从缓存中获取所有用户（键名：redis_all_users）
    :param: None
    :return: Optional[list[dict]] 所有用户列表，如果不存在返回None
    """
    return await get_json_cache("redis_all_users")

# 设置所有用户到缓存 - 键名：redis_all_users  过期时间：600秒
async def set_all_users_to_cache(users: list[dict]) -> bool:
    """
    设置所有用户到缓存（键名：redis_all_users）
    :param: users 所有用户列表 - list[dict]
    :return: True 表示设置成功，False 表示设置失败
    """
    return await set_cache("redis_all_users", users, expire_seconds=600)


# 从缓存中获取用户 - 键名：redis_user_{user_id}
async def get_user_from_cache(user_id: int) -> Optional[dict]:
    """
    从缓存中获取用户（键名：redis_user_{user_id}）
    :param: user_id 用户ID - int
    :return: Optional[dict] 用户数据，如果不存在返回None
    """
    key = f"redis_user_{user_id}"
    return await get_json_cache(key)

# 设置用户到缓存 - 键名：redis_user_{user_id}  过期时间：1200秒
async def set_user_to_cache(user_id: int, user: dict) -> bool:
    """
    设置用户到缓存（键名：redis_user_{user_id}）
    :param: user_id 用户ID - int
    :param: user 用户数据 - dict
    :return: True 表示设置成功，False 表示设置失败
    """
    key = f"redis_user_{user_id}"
    return await set_cache(key, user, expire_seconds=1200)


