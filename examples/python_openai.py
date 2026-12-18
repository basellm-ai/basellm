# BaseLLM (Base Interactive AI gateway) with the OpenAI Python SDK
# pip install openai
# BASELLM_URL: your installation, e.g. http://localhost:3000
# BASELLM_KEY: project API key (sk-ffm-...)
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["BASELLM_URL"] + "/api/v1",
    api_key=os.environ["BASELLM_KEY"],
)
resp = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Hello"}],
    extra_headers={"X-FFM-User": "u-12345"},  # optional, for per-user limits
)
print(resp.choices[0].message.content)
