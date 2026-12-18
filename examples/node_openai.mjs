// BaseLLM (Base Interactive AI gateway) with the OpenAI Node SDK
// npm install openai
// BASELLM_URL: your installation, e.g. http://localhost:3000
// BASELLM_KEY: project API key (sk-ffm-...)
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env.BASELLM_URL + "/api/v1",
  apiKey: process.env.BASELLM_KEY,
});
const resp = await client.chat.completions.create({
  model: "auto",
  messages: [{ role: "user", content: "Hello" }],
});
console.log(resp.choices[0].message.content);
