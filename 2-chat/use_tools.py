import pprint
from typing import List

from openai import OpenAI
from openai.types.chat import ChatCompletionSystemMessageParam, ChatCompletionUserMessageParam, \
    ChatCompletionMessage, ChatCompletionToolMessageParam, ChatCompletion

from tools.tools import tools, call_matched_tool

client = OpenAI(api_key="dummy", base_url="http://localhost:1234/v1")


def chat(conversation: List[
    ChatCompletionMessage | ChatCompletionSystemMessageParam | ChatCompletionUserMessageParam | ChatCompletionToolMessageParam]):
    return client.chat.completions.create(
        model="qwen/qwen3-30b-a3b-2507",
        messages=conversation, tools=tools, tool_choice="auto")


def invoke_tool_call_if_required(agent_response: ChatCompletion, conversation: List[
    ChatCompletionMessage | ChatCompletionSystemMessageParam | ChatCompletionUserMessageParam | ChatCompletionToolMessageParam]):

    agent_message = agent_response.choices[0].message
    conversation.append(agent_message)

    if agent_message.tool_calls:
        for tool_call in agent_message.tool_calls:
            function_name = tool_call.function.name
            function_args = tool_call.function.arguments

            function_result = call_matched_tool(function_name, function_args)

            if function_result != None:
                conversation.append(
                    ChatCompletionToolMessageParam(role="tool", tool_call_id=tool_call.id, content=function_result))


if __name__ == "__main__":
    messages: List[
        ChatCompletionMessage | ChatCompletionSystemMessageParam | ChatCompletionUserMessageParam | ChatCompletionToolMessageParam] = [
        ChatCompletionSystemMessageParam(
            role="system",
            content="You have access to a few tools. Use them when you think it can help answer user questions."),
        ChatCompletionUserMessageParam(
            role="user", content="Find out and summarize the most important financial news this week.")
    ]

    chat_response = chat(messages)
    invoke_tool_call_if_required(chat_response, messages)

    print("Messages so far:")
    for message in messages:
        print(message)

    final_response = chat(messages)

    pprint.pp(final_response)
