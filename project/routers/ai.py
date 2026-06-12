import sys, os
# 添加项目根目录到sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
from fastapi import APIRouter   # APIRouter -- 路由模块，用于定义API接口
from fastapi.responses import StreamingResponse
from project.utils.LangChain_ai import langchain_ai
from project.models.user import AIChat  # 导入AIChat模型类，用于接收用户问题
""" Controller类 """


# 创建APIRouter实例
router = APIRouter(prefix="/ai", tags=["AI"])


""" 此处的流式输出可以使用apifox接口测试工具查看 """
@router.post("/chat")
async def chat(que: AIChat):
    # 调用LangChain模型，获取生成器
    async def stream_generator():
        """ 异步生成器，用于生成流式响应 """
        # 异步遍历生成器的每个段
        async for chunk in langchain_ai(que.question):
            # Apifox工具的SSE大模型流式输出格式要求：
            # 1. 每段都要以 data: 开头
            # 2. 每段结尾都要有两个换行符（\n\n）
            data = json.dumps({"content": chunk})
            res = f'data: {data}\n\n'   # 设置SSE格式 -- JSONPATH提取：$.content
            
            yield res   # {"content":"响应"}
    
    # 返回流式响应
    """  media_type='text/event-stream' -- 表示这是一个流式响应，要使用SSE  """
    return StreamingResponse(stream_generator(),media_type="text/event-stream")
