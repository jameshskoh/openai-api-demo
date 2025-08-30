import pprint

from openai import OpenAI
from openai.types.chat import ChatCompletionSystemMessageParam, ChatCompletionUserMessageParam

client = OpenAI(api_key="dummy", base_url="http://localhost:1234/v1")

system_prompt = "Give user high level instructions, then for each high level instruction, describe its detailed steps. Iterate this kind of nested structure until you think the step is clear enough."

user_prompt = "Please tell me how to solve a Rubiks cube."

messages = [
    ChatCompletionSystemMessageParam(
        role="system",
        content=system_prompt),
    ChatCompletionUserMessageParam(
        role="user", content=user_prompt)
]

chat_response = client.chat.completions.create(
    model="qwen/qwen3-30b-a3b-2507",
    messages=messages, temperature=1.0)

pprint.pp(chat_response)
