function appendMessage(
    container,
    speaker,
    text
) {
    const element = document.createElement(
        "div"
    );

    element.className = "message";

    element.innerHTML = `
        <div class="message-speaker">
            ${escapeHtml(speaker)}
        </div>

        <div class="message-text">
            ${escapeHtml(text)}
        </div>
    `;

    container.appendChild(element);
    container.scrollTop =
        container.scrollHeight;
}

export function showUserMessage(
    container,
    text
) {
    appendMessage(
        container,
        "You",
        text
    );
}

export function showCharacterMessage(
    container,
    character,
    text
) {
    appendMessage(
        container,
        character,
        text
    );
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}
