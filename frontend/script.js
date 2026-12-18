async function sendData() {
    // Шаблон .pptx
    const template = document.getElementById("template").files[0];
    if (!template) {
        alert("Выберите PPTX-файл!");
        return;
    }

    // Режим ввода промпта
    const isFileMode = document.getElementById("pm-file").checked;

    let text = "";

    if (isFileMode) {
        // Режим: .txt файл
        const promptFile = document.getElementById("promptFile").files[0];
        if (!promptFile) {
            alert("Выберите .txt файл с промптом!");
            return;
        }
        text = await promptFile.text();
        if (!text.trim()) {
            alert("Файл с промптом пустой!");
            return;
        }
    } else {
        // Режим: текстовое поле
        text = document.getElementById("text").value;
        if (!text.trim()) {
            alert("Введите текст!");
            return;
        }
    }

    // Количество слайдов
    let slides = document.getElementById("slides").value;
    slides = slides === "" ? 0 : slides;
    if (slides !== 0 && (slides < 1 || slides > 12)) {
        alert("Введите число от 1 до 12!");
        return;
    }

    // Отправка
    const formData = new FormData();
    formData.append("template", template);
    formData.append("text", text);
    if (slides !== 0) formData.append("slides", slides);

    try {
        const response = await fetch("http://localhost:8000/upload", {
            method: "POST",
            body: formData
        });
        const result = await response.json();

        const resultEl = document.getElementById("result");
        if (resultEl) {
            resultEl.textContent = JSON.stringify(result, null, 4);
        } else {
            console.log(result);
        }
    } catch (error) {
        const resultEl = document.getElementById("result");
        if (resultEl) {
            resultEl.textContent = "Ошибка подключения к Backend: " + error;
        } else {
            console.error(error);
        }
    }
}
