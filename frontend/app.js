document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('year').textContent = new Date().getFullYear();

    const mealForm = document.getElementById('mealForm');
    const suggestionForm = document.getElementById('suggestionForm');

    // Make local development simpler
    const API_BASE_URL = 'http://127.0.0.1:8000';

    // Simple markdown to HTML parser for Gemini responses
    function parseMarkdown(text) {
        if (!text) return '';
        let html = text.replace(/^### (.*$)/gim, '<h3>$1</h3>')
                       .replace(/^## (.*$)/gim, '<h2>$1</h2>')
                       .replace(/^# (.*$)/gim, '<h1>$1</h1>')
                       .replace(/\*\*(.*?)\*\*/gim, '<strong>$1</strong>')
                       .replace(/\*(.*?)\*/gim, '<em>$1</em>')
                       .replace(/^\* (.*$)/gim, '<ul><li>$1</li></ul>')
                       .replace(/<\/ul>\n<ul>/gim, '')
                       .replace(/\n$/gim, '<br/>');
        return `<div class="markdown-body">${html}</div>`;
    }

    mealForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const mealItems = document.getElementById('mealItems').value;
        const btnText = mealForm.querySelector('button span');
        const loader = document.getElementById('mealLoader');
        const resultContainer = document.getElementById('mealResult');

        // UI State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        try {
            const response = await fetch(`${API_BASE_URL}/meals/log`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ items: mealItems }),
            });

            const data = await response.json();
            
            if (!response.ok) throw new Error(data.detail || 'Failed to analyze meal.');

            resultContainer.innerHTML = parseMarkdown(data.analysis);
            resultContainer.classList.remove('hidden');
        } catch (error) {
            resultContainer.innerHTML = `<p style="color: #ef4444;">Error: ${error.message}</p>`;
            resultContainer.classList.remove('hidden');
        } finally {
            // Restore UI State
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });

    suggestionForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const cravingItem = document.getElementById('cravingItem').value;
        const btnText = suggestionForm.querySelector('button span');
        const loader = document.getElementById('suggestionLoader');
        const resultContainer = document.getElementById('suggestionResult');

        // UI State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        try {
            const response = await fetch(`${API_BASE_URL}/suggestions/healthy-swap`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ meal_item: cravingItem }),
            });

            const data = await response.json();
            
            if (!response.ok) throw new Error(data.detail || 'Failed to fetch suggestions.');

            resultContainer.innerHTML = parseMarkdown(data.suggestion);
            resultContainer.classList.remove('hidden');
        } catch (error) {
            resultContainer.innerHTML = `<p style="color: #ef4444;">Error: ${error.message}</p>`;
            resultContainer.classList.remove('hidden');
        } finally {
            // Restore UI State
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });
});
