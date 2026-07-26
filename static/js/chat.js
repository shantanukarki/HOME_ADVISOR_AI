async function sendMessage() {

    const input = document.getElementById("chatInput");
    const messages = document.getElementById("chatMessages");

    const question = input.value.trim();

    if (!question) return;

    // User message
    messages.innerHTML += `
        <div class="user-message">
            <strong>You:</strong> ${question}
        </div>
    `;

    input.value = "";

    // Current prediction from the page
    const prediction = window.currentPrediction;

    if (!prediction) {

        messages.innerHTML += `
            <div class="ai-message">
                Please predict a property first before asking AI questions.
            </div>
        `;
    
        return;
    }

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question,
                prediction
            })

        });

        const data = await response.json();

        messages.innerHTML += `
            <div class="ai-message">
                <strong>HomeAdvisor AI:</strong><br>
                ${data.answer}
            </div>
        `;

        messages.scrollTop = messages.scrollHeight;

    }

    catch (err) {

        messages.innerHTML += `
            <div class="ai-message">
                Unable to contact AI assistant.
            </div>
        `;

    }

}

function askQuickQuestion(question){

    document.getElementById("chatInput").value = question;

    sendMessage();

}