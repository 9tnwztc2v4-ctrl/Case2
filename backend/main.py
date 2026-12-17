from fastapi import FastAPI, UploadFile, File, Form  # создание generated-приложения
from fastapi.middleware.cors import CORSMiddleware  # разрешение запросов с другого источника
import os  # работа с папками и путями
import shutil  # копирование содержимого файла

app = FastAPI()  # создание объекта приложения

# Разрешаем сайту обращаться к Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500/"],
    allow_methods=["*"],  # разрешить использовать все методы обращения к generated (get, post...)
    allow_headers=["*"]
)

# Создаём папку для загруженных файлов
os.makedirs("uploads", exist_ok=True)


@app.post("/upload")
async def upload_file(template: UploadFile = File(...), text: str = Form(...)):
    # Получаем название файла
    filename = template.filename

    # Путь для сохранения файла
    file_path = os.path.join("uploads", filename)

    # Сохраняем файл на компьютере
    with open(file_path, "wb") as file:
        shutil.copyfileobj(template.file, file)

    file_promt = "uploads/promt.txt"
    # Сохраняем промт файлом txt
    with open(file_promt, "w") as file:
        file.write(text)
    # Выводим полученный текст в консоль
    print("Полученный текст:", text)
    print("Полученный файл:", filename)

    # # Возвращаем ответ сайту
    # return {
    #     "status": "success",
    #     "filename": filename,
    #     "text": text,
    #     "message": "Файл и текст успешно получены!"
    # }
