export async function getCharacters() {
    const response = await fetch("/api/characters");

    if (!response.ok) {
        throw new Error("Failed to load characters.");
    }

    return response.json();
}

export async function getMemory() {
    const response = await fetch("/api/memory");

    if (!response.ok) {
        throw new Error("Failed to load memory.");
    }

    return response.json();
}

export async function sendMessage(message) {
    const response = await fetch("/api/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message
        })
    });

    if (!response.ok) {
        const error = await response.json().catch(
            () => ({ detail: "Request failed." })
        );

        throw new Error(
            error.detail || "Request failed."
        );
    }

    return response.json();
}

export async function clearMemory() {
    const response = await fetch(
        "/api/memory/clear",
        {
            method: "POST"
        }
    );

    if (!response.ok) {
        throw new Error("Failed to clear memory.");
    }

    return response.json();
}
