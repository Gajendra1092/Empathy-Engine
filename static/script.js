function synthesizeText() {
    const text = document.getElementById('text-input').value.trim();
    const resultsDiv = document.getElementById('results');
    const loadingDiv = document.getElementById('loading');
    const errorDiv = document.getElementById('error');
    
    // Reset display
    resultsDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
    
    // Validate input
    if (!text) {
        errorDiv.textContent = '⚠️ Please enter some text first!';
        errorDiv.classList.remove('hidden');
        return;
    }
    
    if (text.length > 500) {
        errorDiv.textContent = '⚠️ Please keep your text under 500 characters.';
        errorDiv.classList.remove('hidden');
        return;
    }
    
    // Show loading
    loadingDiv.classList.remove('hidden');
    
    // Send request to backend
    fetch('/api/synthesize', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {
        loadingDiv.classList.add('hidden');
        
        if (data.error) {
            errorDiv.textContent = '❌ Error: ' + data.error;
            errorDiv.classList.remove('hidden');
            return;
        }
        
        // Display results
        displayResults(data);
    })
    .catch(error => {
        loadingDiv.classList.add('hidden');
        errorDiv.textContent = '❌ Error: ' + error.message;
        errorDiv.classList.remove('hidden');
    });
}

function displayResults(data) {
    const resultsDiv = document.getElementById('results');
    const emotionResult = document.getElementById('emotion-result');
    const polarityText = document.getElementById('polarity-text');
    const polarityFill = document.getElementById('polarity-fill');
    const voiceConfigList = document.getElementById('voice-config-list');
    const audioSource = document.getElementById('audio-source');
    const audioPlayer = document.getElementById('audio-player');
    
    // Set emotion badge
    emotionResult.textContent = data.emotion.toUpperCase();
    emotionResult.className = 'emotion-badge ' + data.emotion;
    
    // Set polarity bar and text
    const polarity = data.polarity;
    const polarityPercent = ((polarity + 1) / 2) * 100; // Convert -1 to 1 range to 0-100
    polarityFill.style.width = polarityPercent + '%';
    
    let intensityText = '';
    if (Math.abs(polarity) > 0.7) {
        intensityText = '🔥 Very Strong';
    } else if (Math.abs(polarity) > 0.4) {
        intensityText = '💪 Strong';
    } else if (Math.abs(polarity) > 0.1) {
        intensityText = '👍 Subtle';
    } else {
        intensityText = '➡️ Neutral';
    }
    
    polarityText.textContent = `${intensityText} (Score: ${polarity.toFixed(2)})`;
    
    // Set voice config
    voiceConfigList.innerHTML = '';
    voiceConfigList.innerHTML += `<li><strong>Speech Rate:</strong> <span>${data.voice_config.rate} words/min</span></li>`;
    voiceConfigList.innerHTML += `<li><strong>Pitch:</strong> <span>${data.voice_config.pitch}x</span></li>`;
    voiceConfigList.innerHTML += `<li><strong>Volume:</strong> <span>${(data.voice_config.volume * 100).toFixed(0)}%</span></li>`;
    
    // Set audio source
    audioSource.src = data.audio_file;
    audioPlayer.load();
    
    // Show results
    resultsDiv.classList.remove('hidden');
    
    // Auto-play the audio
    setTimeout(() => {
        audioPlayer.play().catch(e => console.log('Autoplay prevented by browser'));
    }, 200);
}

// Allow Ctrl+Enter to synthesize
document.addEventListener('DOMContentLoaded', function() {
    const textInput = document.getElementById('text-input');
    const synthButton = document.getElementById('synthesize-btn');
    
    textInput.addEventListener('keydown', function(event) {
        if (event.key === 'Enter' && event.ctrlKey) {
            event.preventDefault();
            synthesizeText();
        }
    });
    
    // Set focus to input on load
    textInput.focus();
});
