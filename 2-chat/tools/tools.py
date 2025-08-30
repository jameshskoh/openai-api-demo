import json
import string
from typing import Any

from openai.types.chat import ChatCompletionFunctionToolParam
from .horoscope import get_horoscope
from .weather import get_weather
from .search import get_search_result


def call_matched_tool(tool_name: string, tool_args: Any):
    if tool_name == 'get_horoscope':
        json_args = json.loads(tool_args)
        return get_horoscope(json_args["sign"])
    if tool_name == 'get_weather':
        json_args = json.loads(tool_args)
        return get_weather(json_args["city"])
    if tool_name == 'get_search_result':
        json_args = json.loads(tool_args)
        return get_search_result(json_args["query"])
    else:
        return None


get_horoscope_tool = ChatCompletionFunctionToolParam(type="function", function={
    "name": "get_horoscope",
    "description": "Get today's horoscope for an astronomical sign.",
    "parameters": {
        "type": "object",
        "properties": {
            "sign": {
                "type": "string",
                "description": "An astrological sign like Taurus or Aquarius."
            }
        },
        "required": ["sign"]
    }
})


get_weather_tool = ChatCompletionFunctionToolParam(type="function", function={
    "name": "get_weather",
    "description": "Get the city's weather. Returned results are written in Malay, and will require translation.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The city to inquire about weather."
            }
        },
        "required": ["city"]
    }
})

get_search_tool = ChatCompletionFunctionToolParam(type="function", function={
    "name": "get_search_result",
    "description": "Get search result via Tavily.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The subject to search for."
            }
        },
        "required": ["query"]
    }
})

tools = [get_horoscope_tool, get_weather_tool, get_search_tool]
