import {
    clearMemory,
    getMemory,
    sendMessage
} from "./api.js";

import {
    renderCharacters
} from "./characters.js";

import {
    showCharacterMessage,
    showUserMessage
} from "./chat.js";

import {
    setStatus
} from "./settings.js";


const characterList = document.getElementById(
    "character-list"
);

const refreshButton = document.getElementById(
    "refresh-characters"
);

const clearMemoryButton = document.getElementById(
    "clear-memory"
);

const chat = document.getElementById(
    "chat"
);

const memoryView = document.getElementById(
    "memory-view"
);

const messageInput = document.getElementById(
    "message-input"
);

const sendButton = document.getElementById(
    "send-message"
);

const runtimeStatus = document.getElementById(
    "runtime-status"
);


async function refreshCharacters() {
    try {
        await renderCharacters(
            characterList
        );

        setStatus(
            runtimeStatus,
            "Ready"
        );
    } catch (error) {
        setStatus(
            runtimeStatus,
            error.message
        );
    }
}


async function refreshMemory() {
    const memory = await getMemory();

    memoryView.innerHTML = "";

    if (memory.length === 0) {
        memoryView.textContent =
            "No memory yet.";

        return;
    }

    for (const entry of memory.slice(-30)) {
        const element =
            document.createElement("div");

        element.className =
            "memory-entry";

        element.innerHTML = `
            <div class="memory-speaker">
                ${escapeHtml(entry.speaker)}
            </div>

            <div class="memory-text">
                ${escapeHtml(entry.text)}
            </div>
        `;

        memoryView.appendChild(
            element
        );
    }
}


async function submitMessage() {
    const message =
        messageInput.value.trim();

    if (!message) {
        return;
    }

    messageInput.value = "";

    showUserMessage(
        chat,
        message
    );

    setStatus(
        runtimeStatus,
        "Generating..."
    );

    sendButton.disabled = true;

    try {
        const result =
            await sendMessage(message);

        for (
            const response
            of result.responses
        ) {
            showCharacterMessage(
                chat,
                response.character,
                response.text
            );
        }

        await Promise.all([
            refreshCharacters(),
            refreshMemory()
        ]);

        setStatus(
            runtimeStatus,
            "Ready"
        );
    } catch (error) {
        setStatus(
            runtimeStatus,
            error.message
        );
    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
}


sendButton.addEventListener(
    "click",
    submitMessage
);


messageInput.addEventListener(
    "keydown",
    event => {
        if (
            event.key === "Enter"
            && !event.shiftKey
        ) {
            event.preventDefault();
            submitMessage();
        }
    }
);


refreshButton.addEventListener(
    "click",
    refreshCharacters
);


clearMemoryButton.addEventListener(
    "click",
    async () => {
        await clearMemory();
        chat.innerHTML = "";
        await refreshMemory();
        setStatus(
            runtimeStatus,
            "Memory cleared"
        );
    }
);


async function initialize() {
    await refreshCharacters();
    await refreshMemory();
}


function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}


initialize();
