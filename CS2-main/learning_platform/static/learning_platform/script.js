document.addEventListener('DOMContentLoaded', function() {
    const aiInput = document.getElementById('ai-input');
    const askAiButton = document.getElementById('ask-ai-button');
    const aiResponseDiv = document.getElementById('ai-response');
    const runCodeButton = document.getElementById('run-code-button');
    const outputDisplayDiv = document.getElementById('output-display');
    const codeInput = document.getElementById('code-input');
    const csrfToken = document.querySelector('meta[name="csrf_token"]').getAttribute('content');

    askAiButton.addEventListener('click', function() {
        const userQuery = aiInput.value;
        const userCode = codeInput.value;

        fetch('/ask_ai/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken
            },
            body: JSON.stringify({ query: userQuery, code: userCode })
        })
        .then(response => response.json())
        .then(data => {
            if (data.message) {
                aiResponseDiv.textContent = data.message;
            } else {
                aiResponseDiv.textContent = 'Error: Could not get AI response.';
            }
        })
        .catch(error => {
            console.error('Error:', error);
            aiResponseDiv.textContent = 'Error: An error occurred while fetching AI response.';
        });
    });

    runCodeButton.addEventListener('click', function() {
        const userCode = codeInput.value;

        fetch('/execute_code/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken
            },
            body: JSON.stringify({ code: userCode })
        })
        .then(response => response.json())
        .then(data => {
            if (data.message) {
                outputDisplayDiv.textContent = data.message;
            } else {
                outputDisplayDiv.textContent = 'Error: Could not execute code.';
            }
        })
        .catch(error => {
            console.error('Error:', error);
            outputDisplayDiv.textContent = 'Error: An error occurred while executing code.';
        });
    });
});