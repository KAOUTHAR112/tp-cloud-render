from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "hello here we started! i am so excited "

if __name__ == '__main__':
    # Le port est défini par l'environnement Render, sinon 5000 par défaut
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)