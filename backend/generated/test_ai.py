import os
import json
import re

from dotenv import load_dotenv
from openai import OpenAI

# 1. Загружаем настройки
load_dotenv()

YANDEX_API_KEY = os.getenv("YANDEX_API_KEY")
YANDEX_FOLDER_ID = os.getenv("YANDEX_FOLDER_ID")

if not YANDEX_API_KEY or not YANDEX_FOLDER_ID:
    raise ValueError("Не найден API-ключ или ID каталога")

# 2. Подключаемся к Yandex AI Studio
client = OpenAI(
    api_key=YANDEX_API_KEY,
    base_url="https://ai.api.cloud.yandex.net/v1",
    project=YANDEX_FOLDER_ID
)

# 3. Получаем пользовательский промт
user_prompt = input("Введите запрос для создания презентации: ")

# 4. Формируем инструкцию для нейросети
system_prompt = """
Ты — помощник по созданию презентаций PowerPoint.

Твоя задача — преобразовать запрос пользователя
в структурированную презентацию.

Определи подходящую структуру презентации,
последовательность слайдов и их содержание.

Верни результат строго в формате JSON следующей структуры:

{
    "title": "Название презентации",
    "slides": [
        {
            "title": "Заголовок слайда",
            "content": [
                "Тезис 1",
                "Тезис 2",
                "Тезис 3"
            ]
        }
    ]
}

Требования:
- Учитывай тему и пожелания пользователя.
- Определи подходящее количество слайдов.
- Каждый слайд должен раскрывать отдельную часть темы.
- Тезисы должны быть содержательными и краткими.
- Соблюдай логическую последовательность.
- Не добавляй Markdown и пояснения.
- Возвращай только корректный JSON.
"""

# 5. Отправляем запрос Алисе
response = client.responses.create(
    model=f"gpt://{YANDEX_FOLDER_ID}/yandexgpt-5.1",

   # instructions=system_prompt,

    input=user_prompt,

    temperature=0.6,
    max_output_tokens=4000
)

# 6. Проверяем ответ
if response.status != "completed":
    raise RuntimeError(
        f"Генерация не завершена: {response.status}"
    )

if response.error:
    raise RuntimeError(f"Ошибка API: {response.error}")

# 7. Получаем текст ответа
result_text = response.output_text

if not result_text:
    raise ValueError("Нейросеть вернула пустой ответ")
print(result_text)
# 8. Удаляем Markdown-обрамление, если оно есть
result_text = result_text.strip()

result_text = re.sub(
    r"^```(?:json)?\s*|\s*```$",
    "",
    result_text,
    flags=re.IGNORECASE
)

# # 9. Преобразуем JSON в Python-словарь
# presentation = json.loads(result_text)
#
# # 10. Выводим результат
# print("\nНАЗВАНИЕ ПРЕЗЕНТАЦИИ:")
# print(presentation["title"])
#
# print("\nСОДЕРЖАНИЕ:")
#
# for i, slide in enumerate(presentation["slides"], start=1):
#     print(f"\nСлайд {i}: {slide['title']}")
#
#     for point in slide["content"]:
#         print("-", point)
#
# # 11. Сохраняем JSON
# with open("presentation.json", "w", encoding="utf-8") as file:
#     json.dump(
#         presentation,
#         file,
#         ensure_ascii=False,
#         indent=4
#     )
#
# print("\nJSON успешно сохранён!")
