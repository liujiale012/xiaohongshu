from prompt_template import system_template_text, user_template_text
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser  # 新的导入路径
from langchain_core.prompts import ChatPromptTemplate  # 新的导入路径
from xiaohongshu_model import Xiaohongshu


def generate_xiaohongshu(theme, openai_api_key=None):
    # 设置API配置
    api_key = openai_api_key or "sk-e9b71cce05c340898e9588bb9e5b1fb0"
    base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"

    # 创建提示模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template_text),
        ("user", user_template_text)
    ])

    # 配置模型 - 使用你的设置
    model = ChatOpenAI(
        model="qwen-plus",  # 改为你的模型
        api_key=api_key,  # 使用你的API Key
        base_url=base_url,  # 添加base_url
        temperature=0.8,  # 添加温度参数
        max_tokens=2000,  # 添加最大token数
        extra_body={"enable_thinking": False}  # 添加模型特定参数
    )

    # 输出解析器
    output_parser = PydanticOutputParser(pydantic_object=Xiaohongshu)

    # 创建处理链
    chain = prompt | model | output_parser

    # 调用链
    result = chain.invoke({
        "parser_instructions": output_parser.get_format_instructions(),
        "theme": theme
    })

    return result


