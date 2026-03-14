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
        errorDiv.textContent = 'Please enter some text first!';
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
            errorDiv.textContent = 'Error: ' + data.error;
            errorDiv.classList.remove('hidden');
            return;
        }
        
        // Display results
        displayResults(data);
    })
    .catch(error => {
        loadingDiv.classList.add('hidden');
        errorDiv.textContent = 'Error: ' + error.message;
        errorDiv.classList.remove('hidden');
    });
}

function displayResults(data) {
    const resultsDiv = document.getElementById('results');
    const emotionResult = document.getElementById('emotion-result');
    const polarityResult = document.getElementById('polarity-result');
    const voiceConfigList = document.getElementById('voice-config-list');
    const audioSource = document.getElementById('audio-source');
    const audioPlayer = document.getElementById('audio-player');
    
    // Set emotion
    emotionResult.textContent = data.emotion.toUpperCase();
    emotionResult.className = 'emotion-badge ' + data.emotion;
    
    // Set polarity
    polarityResult.textContent = data.polarity.toFixed(2);
    
    // Set voice config
    voiceConfigList.innerHTML = '';
    voiceConfigList.innerHTML += '<li><strong>Rate (Speed):</strong> ' + data.voice_config.rate + ' wpm</li>';
    voiceConfigList.innerHTML += '<li><strong>Pitch:</strong> ' + data.voice_config.pitch + '</li>';
    voiceConfigList.innerHTML += '<li><strong>Volume:</strong> ' + (data.voice_config.volume * 100).toFixed(0) + '%</li>';
    
    // Set audio source
    audioSource.src = data.audio_file;
    audioPlayer.load();
    
    // Show results
    resultsDiv.classList.remove('hidden');
}

// Allow Enter key to synthesize
document.addEventListener('DOMContentLoaded', function() {
    const textInput = document.getElementById('text-input');
    textInput.addEventListener('keydown', function(event) {
        if (event.key === 'Enter' && event.ctrlKey) {
            synthesizeText();
        }
    });
});
