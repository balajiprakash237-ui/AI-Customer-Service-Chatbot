function sendMessage() {

    let inputField = document.getElementById("user-input");

    let message = inputField.value.trim();

    // Prevent empty message
    if (message === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // ==============================
    // USER MESSAGE
    // ==============================

    let userMessage = document.createElement("div");

    userMessage.className = "message user";

    userMessage.innerText = message;

    chatBox.appendChild(userMessage);

    // Auto scroll
    chatBox.scrollTop = chatBox.scrollHeight;

    // Clear input field
    inputField.value = "";

    // ==============================
    // SEND MESSAGE TO FLASK
    // ==============================

    fetch("/get_response", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    })

    .then(response => response.json())

    .then(data => {

        // ==============================
        // BOT MESSAGE
        // ==============================

        let botMessage = document.createElement("div");

        botMessage.className = "message bot";

        botMessage.innerText = data.response;

        chatBox.appendChild(botMessage);

        // Auto scroll
        chatBox.scrollTop = chatBox.scrollHeight;

    })

    .catch(error => {

        console.error("Error:", error);

        let errorMessage = document.createElement("div");

        errorMessage.className = "message bot";

        errorMessage.innerText =
            "Server error. Please try again later.";

        chatBox.appendChild(errorMessage);

    });

}

// ======================================
// PRESS ENTER TO SEND MESSAGE
// ======================================

document.getElementById("user-input")

.addEventListener("keypress", function(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

});