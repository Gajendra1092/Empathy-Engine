from flask import Flask, render_template, request, jsonify
import os
from app.voice_controller import VoiceController

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'output'

# Initialize voice controller
controller = VoiceController()


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/api/synthesize', methods=['POST'])
def synthesize():
    """
    API endpoint to synthesize text
    Expects JSON: {"text": "some text"}
    Returns: emotion, audio file path, and voice config
    """
    data = request.get_json()
    text = data.get('text', '').strip()
    
    if not text:
        return jsonify({'error': 'Text cannot be empty'}), 400
    
    try:
        # Generate unique filename
        import time
        timestamp = int(time.time() * 1000)
        output_filename = f'audio_{timestamp}.wav'
        
        # Process text
        result = controller.process_text(text, output_filename)
        
        return jsonify({
            'success': True,
            'emotion': result['emotion'],
            'polarity': round(result['polarity'], 2),
            'audio_file': f'/output/{output_filename}',
            'voice_config': result['voice_config']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/output/<filename>')
def serve_audio(filename):
    """Serve audio files"""
    return app.send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
