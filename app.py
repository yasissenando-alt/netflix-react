from flask import Flask, render_template, request, jsonify
import requests
import urllib.parse

app = Flask(__name__)
app.secret_key = 'mp3-downloader-secret'

API_BASE_URL = "https://api.kojaxd.dpdns.org/downloader/ytmp3"
API_KEY = "Koja"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    data = request.get_json()
    youtube_url = data.get('url', '')
    
    if not youtube_url:
        return jsonify({'success': False, 'error': 'Please provide a YouTube URL'})
    
    try:
        encoded_url = urllib.parse.quote(youtube_url, safe='')
        api_url = f"{API_BASE_URL}?apikey={API_KEY}&url={encoded_url}"
        
        response = requests.get(api_url, timeout=60)
        result = response.json()
        
        return jsonify(result)
    except requests.exceptions.Timeout:
        return jsonify({'success': False, 'error': 'Request timed out. Please try again.'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
