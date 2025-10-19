from flask import Flask, send_file
import os

app = Flask(__name__)

@app.route('/get_text')
def get_text():
    file_path = 'text.txt'
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return "File not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
