
const form = document.getElementById("chat-form");
const questionInput = document.getElementById("question");
const categorySelect = document.getElementById("category");
const messagesContainer = document.getElementById("messages");
const sendButton = document.getElementById("send-button");
const connectionStatus = document.getElementById("connection-status");


/* =====================================================
   PROTEÇÃO CSRF
===================================================== */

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
            throw new Error(
                "Não foi possível obter o token CSRF."
            );
        }

        token = getCookie("csrftoken");
    }

    if (!token) {
        throw new Error("Token CSRF indisponível.");
    }

    return token;
}


/* =====================================================
   MENSAGENS DO CHAT
===================================================== */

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

    // Retorna o elemento para permitir adicionar avaliação.
    return wrapper;
}


/* =====================================================
   FONTES INSTITUCIONAIS
===================================================== */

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


/* =====================================================
   AVALIAÇÃO DAS RESPOSTAS
===================================================== */

function appendFeedback(messageElement, token) {
    const panel = document.createElement("div");

    panel.className = "feedback-panel";

    const question = document.createElement("p");

    question.className = "feedback-question";
    question.textContent = "Esta resposta foi útil?";

    const actions = document.createElement("div");

    actions.className = "feedback-actions";

    const yesButton = document.createElement("button");

    yesButton.type = "button";
    yesButton.className = "feedback-button";
    yesButton.textContent = "👍 Sim";

    const noButton = document.createElement("button");

    noButton.type = "button";
    noButton.className = "feedback-button";
    noButton.textContent = "👎 Não";

    const status = document.createElement("p");

    status.className = "feedback-status";
    status.setAttribute("aria-live", "polite");

    yesButton.addEventListener("click", () => {
        submitFeedback(
            token,
            true,
            panel,
            [yesButton, noButton]
        );
    });

    noButton.addEventListener("click", () => {
        submitFeedback(
            token,
            false,
            panel,
            [yesButton, noButton]
        );
    });

    actions.appendChild(yesButton);
    actions.appendChild(noButton);

    panel.appendChild(question);
    panel.appendChild(actions);
    panel.appendChild(status);

    messageElement.appendChild(panel);

    messagesContainer.scrollTop =
        messagesContainer.scrollHeight;
}


/* =====================================================
   ENVIO DA AVALIAÇÃO PARA O DJANGO
===================================================== */

async function submitFeedback(token, util, panel, buttons) {

    buttons.forEach(button => {
        button.disabled = true;
    });

    const status = panel.querySelector(
        ".feedback-status"
    );

    status.textContent = "Enviando avaliação...";

    try {
        const csrfToken = await ensureCsrfToken();

        const response = await fetch(
            "/api/v1/feedback/",
            {
                method: "POST",

                credentials: "same-origin",

                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },

                body: JSON.stringify({
                    token: token,
                    util: util
                })
            }
        );

        const data = await response.json();

        // Avaliação já registrada ou token utilizado.
        if (response.status === 409) {
            status.textContent =
                data.message ||
                "Esta resposta já foi avaliada.";

            return;
        }

        if (!response.ok) {
            throw new Error(
                data.message ||
                "Não foi possível registrar a avaliação."
            );
        }

        status.textContent =
            data.message ||
            "Obrigado pela sua avaliação!";

    } catch (error) {
        console.error(
            "Erro ao enviar avaliação:",
            error
        );

        status.textContent =
            "Não foi possível registrar sua avaliação. Tente novamente.";

        // Permite tentar novamente em caso de falha.
        buttons.forEach(button => {
            button.disabled = false;
        });
    }
}


/* =====================================================
   CARREGAMENTO DAS CATEGORIAS
===================================================== */

async function loadCategories() {
    try {
        const response = await fetch(
            "/api/v1/categories/",
            {
                credentials: "same-origin"
            }
        );

        if (!response.ok) {
            throw new Error(
                "Falha ao carregar categorias."
            );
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


/* =====================================================
   ENVIO DAS PERGUNTAS
===================================================== */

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

        const response = await fetch(
            "/api/v1/messages/",
            {
                method: "POST",

                credentials: "same-origin",

                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },

                body: JSON.stringify(payload)
            }
        );

        const data = await response.json();

        // Exibe a resposta do assistente.
        const assistantMessage = appendMessage(
            data.message ||
            "Não foi possível obter uma resposta.",
            "assistant"
        );

        // Exibe a fonte institucional, quando disponível.
        if (data.source_title && data.source_url) {
            appendSource(
                data.source_title,
                data.source_url
            );
        }

        // Disponibiliza avaliação quando o backend
        // retornar um token válido.
        if (data.feedback_token) {
            appendFeedback(
                assistantMessage,
                data.feedback_token
            );
        }

        if (!response.ok) {
            console.warn(
                "A API retornou status:",
                response.status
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


/* =====================================================
   EVENTO DE ENVIO DO FORMULÁRIO
===================================================== */

form.addEventListener(
    "submit",
    async function(event) {
        event.preventDefault();

        const question = questionInput.value.trim();

        if (!question) {
            return;
        }

        appendMessage(question, "user");

        questionInput.value = "";

        await sendQuestion(question);
    }
);


/* =====================================================
   ENVIO PELO ENTER
===================================================== */

questionInput.addEventListener(
    "keydown",
    function(event) {
        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {
            event.preventDefault();

            form.requestSubmit();
        }
    }
);


/* =====================================================
   INICIALIZAÇÃO
===================================================== */

loadCategories();
