let currentBarcode = null;
let isAccepted = false;

async function searchMaterial() {
    const barcode = document.getElementById("barcode").value.trim();
    const status = document.getElementById("search-status");

    if (!barcode) {
        status.innerText = "Введите штрих-код";
        return;
    }

    status.innerText = "Поиск...";

    try {
        const response = await fetch(`/warehouse/api/search/?barcode=${encodeURIComponent(barcode)}`);
        const data = await response.json();

        if (!data.found) {
            status.innerText = "❌ Не найден";

            clearForm();
            currentBarcode = barcode;
            isAccepted = false;

            return;
        }

        currentBarcode = barcode;
        isAccepted = data.accepted;

        fillForm(data);

        status.innerText = data.accepted
            ? "⚠ Уже принят"
            : "✅ Найден";

    } catch (e) {
        status.innerText = "Ошибка запроса";
    }
}

function fillForm(data) {
    const name = document.getElementById("name");
    const width = document.getElementById("width");
    const weight = document.getElementById("weight");

    name.value = data.name;
    name.disabled = true;

    width.value = data.width;
    weight.value = data.weight;

    const locked = data.accepted;

    width.disabled = locked;
    weight.disabled = locked;
}

function clearForm() {
    const name = document.getElementById("name");
    const width = document.getElementById("width");
    const weight = document.getElementById("weight");

    name.value = "";
    name.disabled = false;

    width.value = "";
    weight.value = "";

    width.disabled = false;
    weight.disabled = false;
}

async function acceptMaterial() {
    const status = document.getElementById("accept-status");

    const name = document.getElementById("name").value;
    const width = document.getElementById("width").value;
    const weight = document.getElementById("weight").value;

    if (!currentBarcode) {
        status.innerText = "Сначала выполните поиск";
        return;
    }

    if (!name || !width || !weight) {
        status.innerText = "Заполните обязательные поля";
        return;
    }

    if (isAccepted) {
        status.innerText = "Уже принят";
        return;
    }

    try {
        const response = await fetch("/warehouse/api/accept/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCSRFToken()
            },
            body: JSON.stringify({
                barcode: currentBarcode,
                name,
                width,
                weight
            })
        });

        const data = await response.json();

        if (data.status === "accepted") {
            status.innerText = "Принято";
            isAccepted = true;

            document.getElementById("width").disabled = true;
            document.getElementById("weight").disabled = true;
        }

        if (data.status === "already accepted") {
            status.innerText = "Уже принято";
        }

    } catch (e) {
        console.error(e); // 👈 обязательно
        status.innerText = "Ошибка сохранения";
    }
}

function getCSRFToken() {
    return document.cookie
        .split("; ")
        .find(row => row.startsWith("csrftoken="))
        ?.split("=")[1];
}
