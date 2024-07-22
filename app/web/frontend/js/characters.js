import { getCharacters } from "./api.js";

export async function renderCharacters(container) {
    const characters = await getCharacters();

    container.innerHTML = "";

    if (characters.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                No characters found.
            </div>
        `;

        return characters;
    }

    for (const character of characters) {
        const element = document.createElement(
            "div"
        );

        element.className = "character-card";

        element.innerHTML = `
            <div class="character-name">
                ${escapeHtml(character.name)}
            </div>

            <div class="character-meta">
                ${escapeHtml(character.caste)}
            </div>

            <div class="character-aliases">
                ${escapeHtml(
                    character.aliases.join(", ")
                )}
            </div>
        `;

        container.appendChild(element);
    }

    return characters;
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}
