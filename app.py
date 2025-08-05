import os
from flask import Flask
from config_server import ConfigServerClient

app = Flask(__name__)

config_server = ConfigServerClient()
config = {}

def load_configuration():
    """Load configuration from config server at startup"""
    try:
        config_data = config_server.load()
        print("Configuration loaded successfully")
        return config_data
    except Exception as e:
        print(f"Failed to load configuration: {str(e)}")
        raise e

# Load configuration at startup
config = load_configuration()

@app.route('/restaurant')
def restaurant():
    return f"Today's special is: {config.get('cook.special', 'none')}"

@app.route('/restaurant/secret-menu')
def secret_menu():
    return f"{config.get('secretMenu', 'none')}"

@app.route('/restaurant/dessert-menu')
def dessert_menu():
    return f"{config_server.load_text_resource('dessert.json') or 'none'}"

if __name__ == '__main__':
    port = int(os.getenv("PORT", '8080'))
    app.run(host='0.0.0.0', port=port)
