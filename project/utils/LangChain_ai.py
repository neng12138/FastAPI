# langchain_community.chat_models - 聊天模型模块
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.output_parsers import StrOutputParser
import asyncio, sys, io



# 初始化模型 -- qwen3-max是聊天模型，支持对话和任务
model = ChatTongyi(model="qwen3-max")

"""
此处的模型设计得很简单，只是调用了LangChain的模型，获取模型回答。
真正业务场景中，需要根据具体需求添加更多的逻辑，如RAG、长期记忆、agent等。
"""
async def langchain_ai(question: str):
    """
    调用LangChain模型，回答用户的问题（流式输出）
    :param question: 用户的问题（str）
    :return: 模型回答（流式输出）- 异步生成器
    """
    # 构建对话消息列表
    messages = [("system","你是一个智能助手, 你可以回答用户的问题"), ("human", question)]
    # 调用模型，返回模型输出
    chain = model | StrOutputParser()
    # 流式执行链
    async for chunk in chain.astream(input=messages):
        yield chunk



if __name__ == "__main__":
    # 设置标准输出为utf-8编码，解决Windows终端编码问题
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    # 异步测试函数
    async def test():
        # 调用LangChain_ai函数，获取生成器
        async for chunk in langchain_ai("我今天心情不好"):
            print(chunk, end="", flush=True)  # 逐段打印，flush确保立即输出

    # 运行测试
    asyncio.run(test())
