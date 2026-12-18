async function sendData() {
    // Название презентации
    const title = document.getElementById("title").value.trim();
    if (!title) {
        alert("Введите название презентации!");
        document.getElementById("title").focus();
        return;
    }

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
        text = document.getElementById("text").value;
        if (!text.trim()) {
            alert("Введите текст!");
            return;
        }
    }

    // Количество слайдов
    const rawSlides = document.getElementById("slides").value.trim();
    let slides = null;
    if (rawSlides !== "") {
        slides = Number(rawSlides);
        if (!Number.isInteger(slides) || slides < 1 || slides > 12) {
            alert("Введите целое число от 1 до 12!");
            return;
        }
    }

    const formData = new FormData();
    formData.append("title", title);
    formData.append("template", template);
    formData.append("text", text);
    if (slides !== null) formData.append("slides", slides);

    try {
        const response = await fetch("http://localhost:8000/upload", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            const errText = await response.text();
            alert("Backend вернул ошибку: " + response.status + "\n" + errText);
            return;
        }

        const result = await response.json();
        sessionStorage.setItem("presentationResult", JSON.stringify(result));
        window.location.href = "final.html";
    } catch (error) {
        alert("Ошибка подключения к Backend: " + error);
    }
}
