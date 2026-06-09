document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chatForm");
    const userInput = document.getElementById("userInput");
    const chatHistory = document.getElementById("chatHistory");

    // Scroll to the bottom of the chat history
    function scrollToBottom() {
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    // Add a message bubble to the UI
    function appendMessage(role, content) {
        const messageDiv = document.createElement("div");
        messageDiv.classList.add("message");
        messageDiv.classList.add(`${role}-message`);
        
        const contentDiv = document.createElement("div");
        contentDiv.classList.add("message-content");
        
        // Simple markdown handling for bold text and line breaks
        let formattedContent = content
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\n/g, '<br>');
            
        contentDiv.innerHTML = formattedContent;
        messageDiv.appendChild(contentDiv);
        chatHistory.appendChild(messageDiv);
        scrollToBottom();
    }

    // Add a typing indicator
    function showTypingIndicator() {
        const typingDiv = document.createElement("div");
        typingDiv.classList.add("typing-indicator");
        typingDiv.id = "typingIndicator";
        
        for (let i = 0; i < 3; i++) {
            const dot = document.createElement("div");
            dot.classList.add("typing-dot");
            typingDiv.appendChild(dot);
        }
        
        chatHistory.appendChild(typingDiv);
        scrollToBottom();
    }

    // Remove typing indicator
    function removeTypingIndicator() {
        const indicator = document.getElementById("typingIndicator");
        if (indicator) {
            indicator.remove();
        }
    }

    // Handle form submission
    chatForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        
        const message = userInput.value.trim();
        if (!message) return;
        
        // 1. Add User Message
        appendMessage("user", message);
        userInput.value = "";
        
        // 2. Show typing indicator
        showTypingIndicator();
        
        // 3. Send Request to FastAPI backend
        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message: message })
            });
            
            const data = await response.json();
            
            // 4. Remove typing indicator and add response
            removeTypingIndicator();
            appendMessage("assistant", data.response);
            
        } catch (error) {
            removeTypingIndicator();
            appendMessage("assistant", `Error: Could not connect to the server. Please ensure the backend is running.`);
            console.error("Chat error:", error);
        }
    });
});
