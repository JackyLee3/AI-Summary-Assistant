import os

from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


def summarize_text(text):

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role": "system",
                "content": "你是一个专业的文本总结助手"
            },
            {
                "role": "user",
                "content": f"""
请总结下面文本：

{text}


要求输出：

1. 内容摘要
2. 三个核心观点
3. 后续行动建议

"""
            }
        ]
    )


    return response.choices[0].message.content