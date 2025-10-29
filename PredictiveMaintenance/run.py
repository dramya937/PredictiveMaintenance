from app import create_app
import os
app = create_app()
# Example: configure API key for local testing
app.config['API_KEY'] = os.environ.get('API_KEY', 'testkey123')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
