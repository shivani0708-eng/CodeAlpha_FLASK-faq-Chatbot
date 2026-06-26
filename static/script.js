async function sendMessage() {

    let input = document.getElementById("userInput");
    let message = input.value.trim();

    if (!message) return;

    let chatbox = document.getElementById("chatbox");

    chatbox.innerHTML += `
        <div class="user">
           <strong>You</strong><br>
            ${message}
        </div>`;
    chatbox.scrollTop = chatbox.scrollHeight;

    let response = await fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    });

    let data = await response.json();

    chatbox.innerHTML += `
        <div class="bot">
           <strong>Bot</strong><br>
           ${data.answer}
        </div>`;
    chatbox.scrollTop = chatbox.scrollHeight;

    input.value = "";
    input.focus();
}

    document.getElementById("userInput").addEventListener("keypress", function(event) {

    if (event.key === "Enter") {
        event.preventDefault();
        sendMessage();
    }

});
