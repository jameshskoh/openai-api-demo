import pprint

from openai import OpenAI

client = OpenAI(api_key="dummy", base_url="http://localhost:1234/v1")

prompt = "Give user high level instructions, then for each high level instruction, describe its detailed steps. Iterate this kind of nested structure until you think the step is clear enough."

embed_response = client.embeddings.create(input=prompt, model="text-embedding-qwen3-embedding-0.6b")

pprint.pp(embed_response)
