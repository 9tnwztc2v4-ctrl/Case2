async function sendData() {

        // Получаем выбранный файл
        const file = document.getElementById("template").files[0];

        // Получаем текст
        const text = document.getElementById("text").value;

        // Проверяем заполнение полей
        if (!file) {
            alert("Выберите PPTX-файл!");
            return;
        }

        if (!text.trim()) {
            alert("Введите текст!");
            return;
        }

        // Создаём объект FormData
        const formData = new FormData();

        // Добавляем файл и текст
        formData.append("template", file);
        formData.append("text", text);

        try {

            // Отправляем запрос на Backend
            const response = await fetch(
                "http://localhost:8000/upload",
                {
                    method: "POST",
                    body: formData
                }
            );

            // Получаем ответ
            const result = await response.json();

            // Выводим ответ на сайт
            document.getElementById("result").textContent =
                JSON.stringify(result, null, 4);

        } catch (error) {

            document.getElementById("result").textContent =
                "Ошибка подключения к Backend: " + error;

        }
    }
