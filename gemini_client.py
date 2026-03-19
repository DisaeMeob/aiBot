import asyncio

from google import genai
from config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)

async def get_answer(prompt):
    response = await asyncio.to_thread(client.models.generate_content,
        model="gemini-3-flash-preview", contents=prompt +
'.Используй красивое форматирование,тематические смайлы для тг.Ответ средней длины(100+- символов), не используя *`_'
)
    return response.text