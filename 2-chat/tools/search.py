import string

from tavily import TavilyClient
import os


def get_search_result(query: string):
    api_key = os.getenv('TAVILY_API_KEY')
    tavily_client = TavilyClient(api_key=api_key)

    return str(tavily_client.search(query, max_results=30))
