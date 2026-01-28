document.getElementById('moderationForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const submitBtn = e.target.querySelector('.submit-btn');
    const originalBtnText = submitBtn.innerHTML;
    submitBtn.innerHTML = 'Processing...';
    submitBtn.disabled = true;

    const userId = document.getElementById('userId').value;
    const communityId = document.getElementById('communityId').value;
    const content = document.getElementById('content').value;

    const resultCard = document.getElementById('resultCard');
    const placeholder = document.getElementById('placeholderState');

    // Reset UI
    resultCard.classList.add('hidden');
    resultCard.classList.remove('visible');
    placeholder.style.display = 'flex';

    try {
        const response = await fetch('http://localhost:8000/moderate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: userId,
                community_id: communityId,
                content: content
            })
        });

        const data = await response.json();

        // Update UI with results
        placeholder.style.display = 'none';
        resultCard.classList.remove('hidden');
        resultCard.classList.add('visible');

        const decisionText = document.getElementById('decisionText');
        const reasonText = document.getElementById('reasonText');
        const confidenceText = document.getElementById('confidenceText');

        decisionText.textContent = data.decision;
        reasonText.textContent = data.reason || 'No specific reason provided';

        // Handle optional confidence field if your API provides it
        confidenceText.textContent = data.confidence ? `${(data.confidence * 100).toFixed(1)}%` : 'N/A';

        // Style based on decision
        decisionText.className = ''; // clear classes
        if (data.decision === 'ALLOW') {
            decisionText.classList.add('decision-allow');
        } else {
            decisionText.classList.add('decision-block');
        }

    } catch (error) {
        console.error('Error:', error);
        alert('Failed to connect to the moderation server. Please ensure the backend is running.');
    } finally {
        submitBtn.innerHTML = originalBtnText;
        submitBtn.disabled = false;
    }
});
