
const form = document.getElementById("chat-form");
const questionInput = document.getElementById("question");
const categorySelect = document.getElementById("category");
const messagesContainer = document.getElementById("messages");
const sendButton = document.getElementById("send-button");
const connectionStatus = document.getElementById("connection-status");


function getCookie(name) {
    const cookies = document.cookie
        ? document.cookie.split(";")
        : [];

    for (const cookie of cookies) {
        const trimmed = cookie.trim();

        if (trimmed.startsWith(name + "=")) {
            return decodeURIComponent(
                trimmed.substring(name.length + 1)
            );
        }
    }

    return null;
}


async function ensureCsrfToken() {
    let token = getCookie("csrftoken");

    if (!token) {
        const response = await fetch("/api/v1/csrf/", {
            credentials: "same-origin"
        });

        if (!response.ok) {
            throw new Error("Não foi possível obter o token CSRF.");
        }

        token = getCookie("csrftoken");
    }

    if (!token) {
        throw new Error("Token CSRF indisponível.");
    }

    return token;
}


function appendMessage(text, sender) {
    const wrapper = document.createElement("div");

    wrapper.className = `message message--${sender}`;

    const bubble = document.createElement("div");

    bubble.className = "message-bubble";
    bubble.textContent = text;

    wrapper.appendChild(bubble);

    messagesContainer.appendChild(wrapper);

    messagesContainer.scrollTop =
        messagesContainer.scrollHeight;
}


function appendSource(title, url) {
    try {
        const parsed = new URL(url);

        const allowedHosts = [
            "aginov.unemat.br",
            "unemat.br"
        ];

        if (
            parsed.protocol !== "https:" ||
            !allowedHosts.includes(parsed.hostname)
        ) {
            return;
        }

        const note = document.createElement("p");
        note.className = "source-note";

        const link = document.createElement("a");

        link.href = parsed.href;
        link.textContent = title;
        link.target = "_blank";
        link.rel = "noopener noreferrer";

        note.append("Fonte: ", link);

        messagesContainer.appendChild(note);

        messagesContainer.scrollTop =
            messagesContainer.scrollHeight;

    } catch {
        return;
    }
}


async function loadCategories() {
    try {
        const response = await fetch("/api/v1/categories/", {
            credentials: "same-origin"
        });

        if (!response.ok) {
            throw new Error("Falha ao carregar categorias.");
        }

        const data = await response.json();

        data.categories.forEach(category => {
            const option = document.createElement("option");

            option.value = category.codigo;
            option.textContent = category.rotulo;

            categorySelect.appendChild(option);
        });

        connectionStatus.textContent =
            "Serviço conectado · " +
            data.categories.length +
            " categorias disponíveis";

    } catch (error) {
        connectionStatus.textContent =
            "Categorias temporariamente indisponíveis.";

        console.error(error);
    }
}


async function sendQuestion(question) {
    sendButton.disabled = true;
    questionInput.disabled = true;

    try {
        const csrfToken = await ensureCsrfToken();

        const payload = {
            question: question
        };

        if (categorySelect.value) {
            payload.category = categorySelect.value;
        }

        const response = await fetch("/api/v1/messages/", {
            method: "POST",

            credentials: "same-origin",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrfToken
            },

            body: JSON.stringify(payload)
        });

        const data = await response.json();

        appendMessage(
            data.message ||
            "Não foi possível obter uma resposta.",
            "assistant"
        );

        if (data.source_title && data.source_url) {
            appendSource(
                data.source_title,
                data.source_url
            );
        }

    } catch (error) {
        console.error(error);

        appendMessage(
            "Não foi possível conectar ao serviço. " +
            "Tente novamente mais tarde.",
            "assistant"
        );

    } finally {
        sendButton.disabled = false;
        questionInput.disabled = false;
        questionInput.focus();
    }
}


form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    appendMessage(question, "user");

    questionInput.value = "";

    await sendQuestion(question);
});


questionInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        form.requestSubmit();
    }
});


loadCategories();
