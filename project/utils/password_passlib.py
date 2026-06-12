""" 此模块用于密码哈希和验证 -- 本项目未使用到 """
from passlib.context import CryptContext



# 创建密码上下文，使用pbkdf2_sha256算法
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    对密码进行加密（哈希处理）
    
    Args:
        password: 密码
    Returns:
        str: 加密后的密码（哈希值）
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码是否正确
    
    Args:
        plain_password: 密码
        hashed_password: 加密后的密码（哈希值）
    Returns:
        bool: 密码是否正确，True表示正确，False表示错误
    """
    return pwd_context.verify(plain_password, hashed_password)


if __name__ == "__main__":
    # 测试密码哈希和验证
    password = "mysecretpassword"
    
    # 加密密码
    hashed = hash_password(password)
    print(f"密码: {password}")
    print(f"加密后的密码: {hashed}")
    # 验证密码
    is_valid = verify_password(password, hashed)
    print(f"密码验证结果: {is_valid}")
    
