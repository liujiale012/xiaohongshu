from pydantic import BaseModel, Field
from typing import List

class Xiaohongshu(BaseModel):
    titles: List[str] = Field(description="小红书的5个标题", min_length=5, max_length=5)
    content: str = Field(description="小红书的正文内容")

# 测试
if __name__ == "__main__":
    data = {
        "titles": ["春季穿搭分享", "美妆教程", "生活小技巧", "旅行攻略", "美食探店"],
        "content": "今天来分享一些实用的内容..."
    }
    xhs = Xiaohongshu(**data)
    print("✅ 创建成功!")
    print(f"标题: {xhs.titles}")
    print(f"内容: {xhs.content}")