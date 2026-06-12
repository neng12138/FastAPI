""" 此模块用于生成JWT Token令牌和验证Token -- 本项目未使用到 """
import jwt
import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict

# 定义JWT Token令牌的配置参数
SECRET_KEY = "your-secret-key-change-this-in-production-123456789-hello-fastapi"
# 算法：HS256（HMAC with SHA256）
ALGORITHM = "HS256"
# 过期时间：60分钟
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def generate_token(user_id: int, username: str, expires_delta: Optional[timedelta] = None) -> str:
    """
    生成JWT Token令牌

    Args:
        user_id: 用户ID
        username: 用户名
        expires_delta: token过期时间增量，默认60分钟
    Returns:
        str: 生成的JWT token字符串
    """
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # 载荷 -- 存放一部分信息，后续需要时可以从token中提取
    payload = {
        "user_id": user_id, # 用户ID
        "username": username,   # 用户名
        "token_id": str(uuid.uuid4()),  # token_id
        "exp": expire,  # 过期时间
        "iat": datetime.now(timezone.utc)   # 生成时间
    }
    
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def verify_token(token: str) -> Optional[Dict]:
    """
    验证JWT Token令牌
    
    Args:
        token: JWT token字符串
    Returns:
        Optional[Dict]: 如果验证成功返回payload字典，失败返回None
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        print("Token已过期")
        return None
    except jwt.InvalidTokenError:
        print("无效的Token")
        return None



if __name__ == "__main__":
    # 生成Token
    token = generate_token(user_id=1011, username="testuser_1011")
    print(f"生成的Token: {token}")
    # 验证Token并获取Token负载信息
    payload = verify_token(token)
    if payload:
        print(f"验证成功，用户ID: {payload.get('user_id')}, 用户名: {payload.get('username')}")
