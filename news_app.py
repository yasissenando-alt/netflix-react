from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__, template_folder='news_templates', static_folder='news_static')
app.secret_key = 'startcope-news-secret'

API_KEY = os.environ.get('NEWSDATA_API_KEY')
API_BASE_URL = "https://newsdata.io/api/1/latest"

@app.route('/')
def index():
    return render_template('news.html')

@app.route('/api/news', methods=['GET'])
def get_news():
    query = request.args.get('q', 'Philippines')
    
    try:
        api_url = f"{API_BASE_URL}?apikey={API_KEY}&q={query}&language=en"
        response = requests.get(api_url, timeout=30)
        result = response.json()
        return jsonify(result)
    except requests.exceptions.Timeout:
        return jsonify({'status': 'error', 'message': 'Request timed out'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
