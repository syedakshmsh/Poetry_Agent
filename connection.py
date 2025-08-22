from agents import Agent , Runner, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv #Yeh humein .env file se environment variables ko Python mein load karne mein madad karta hai.
import os






load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY") #Ye key Google Gemini AI se baat karne ke liye zaroori hoti hai.
print(gemini_api_key)    #Ye part .env file se ek secret key (API key) uthata hai.



external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
) #Yahan pe hum Google ke Gemini AI se connect ho rahe hain.

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)