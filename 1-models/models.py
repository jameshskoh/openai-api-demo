import pprint

from openai import OpenAI

client = OpenAI(api_key="dummy", base_url="http://localhost:1234/v1")

model_response = client.models.list()

pprint.pp(model_response)

