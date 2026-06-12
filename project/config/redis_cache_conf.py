""" redis -- 非关系数据库配置（ key-value 存储 ） """
import redis.asyncio as redis
import json
from typing import Optional, Any

# redis -- 配置项
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0

# 创建 redis 的连接对象 （连接前记得先启动 redis 服务）
redis_client = redis.Redis(
    host=REDIS_HOST,    # redis主机地址
    port=REDIS_PORT,    # redis端口号
    db=REDIS_DB,        # redis数据库索引，默认0（0~15个数据库）
    decode_responses=True,  # 是否将字节数据转换为字符串
    password=None,      # redis密码（默认None）
)

"""
    后端缓存设置思路：
        1. 选取需要加缓存的API接口（根据业务场景判断）
        2. 定义缓存的键名（唯一）
        3. API接口一开始 从缓存中读取数据（get），如果存在则直接返回缓存数据（有可能要改格式）
        4. API接口操作数据库完成后 设置/更新缓存（set/setex）
"""

# get() -> 读取缓存值
async def get_cache(key: str) -> Optional[str]:
    """
    读取redis中的缓存值（支持字符串）
    
    Args:
        key: 键名
    Returns:
        Optional[str]: 字符串值，如果不存在返回None
    """
    try:
        value = await redis_client.get(key)
        return value
    except Exception as e:
        print(f"读取redis缓存失败: {e}")
        return None

# get() -> 读取缓存值
async def get_json_cache(key: str) -> Optional[Any]:
    """
    读取redis中的列表或字典内容（支持JSON格式）
    
    Args:
        key: 键名
    Returns:
        Optional[Any]: 列表或字典值，如果不存在返回None
    """
    try:
        value = await redis_client.get(key)
        if value:
            return json.loads(value)    # 将JSON字符串转换为Python对象
        return None
    except Exception as e:
        print(f"读取redis的JSON缓存值失败: {e}")
        return None

# set() -> 设置缓存
# setex() -> 设置缓存和缓存过期时间
async def set_cache(key: str, value: Any, expire_seconds: Optional[int] = None) -> bool:
    """
    设置redis缓存
    
    Args:
        key: 键名
        value: 值（支持字符串、列表、字典）
        expire_seconds: 过期时间（秒），默认None表示永不过期
    Returns:
        bool: 是否设置成功，成功返回True，失败返回False
    """
    try:
        # 如果值是列表或字典，转换为JSON字符串
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)
        
        # 设置缓存
        if expire_seconds:
            await redis_client.setex(key, expire_seconds, value)  # 设置缓存过期时间
        else:
            await redis_client.set(key, value)  # 永不过期
        
        return True
    except Exception as e:
        print(f"设置redis缓存失败: {e}")
        return False


"""
    一、ORM对象不能直接缓存，需要转换为字符串、字典或列表
        解决方法：
            1. from fastapi.encoders import jsonable_encoder
            2. json对象 = jsonable_encoder( ORM对象 )   # 将ORM对象转换为json字符串
            3. set_cache("key", json对象)

    二、缓存内容的过期时间设置（经验）
        分类、配置内容-7200  列表内容-600  详情内容-1800  验证码-120
"""


if __name__ == "__main__":
    import asyncio
    
    async def main():
        """示例代码"""
        print("=== Redis缓存操作示例 ===")
        
        # 1. 设置字符串缓存
        print("\n1. 设置字符串缓存:")
        result = await set_cache("name", "张三")
        print(f"设置字符串结果: {result}")
        # 2. 读取字符串缓存
        print("\n2. 读取字符串缓存:")
        name = await get_cache("name")
        print(f"读取到的name: {name}")
        
        # 3. 设置带过期时间的缓存
        print("\n3. 设置带过期时间的缓存:")
        result = await set_cache("token", "abc123", expire_seconds=3600)
        print(f"设置带过期时间的缓存结果: {result}")

        # 4. 设置字典缓存
        print("\n4. 设置字典缓存:")
        user_info = {"id": 1, "name": "张三", "email": "zhangsan@example.com"}
        result = await set_cache("user_1", user_info)
        print(f"设置字典缓存结果: {result}")
        # 5. 读取字典缓存
        print("\n5. 读取字典缓存:")
        user = await get_json_cache("user_1")
        print(f"读取到的用户信息: {user}")
        
        # 6. 设置列表缓存
        print("\n6. 设置列表缓存:")
        fruits = ["苹果", "香蕉", "橙子"]
        result = await set_cache("fruits", fruits)
        print(f"设置列表缓存结果: {result}")
        # 7. 读取列表缓存
        print("\n7. 读取列表缓存:")
        fruits_list = await get_json_cache("fruits")
        print(f"读取到的水果列表: {fruits_list}")
        
        print("\n=== 示例完成 ===")
    
    # 运行示例
    asyncio.run(main())

