from flask import Flask, render_template, request
import sys

app = Flask(__name__)

def encrypt(text, key):
    encrypted = []
    for char in text:
        if char.isupper():
            idx = (ord(char) - ord('A') + key) % 26
            encrypted.append(chr(ord('A') + idx))
        elif char.islower():
            idx = (ord(char) - ord('a') + key) % 26
            encrypted.append(chr(ord('a') + idx))
        else:
            encrypted.append(char)
    return ''.join(encrypted)

def decrypt(text, key):
    return encrypt(text, -key)

def brute_force_decrypt(text):
    results = []
    for key in range(1, 26):
        results.append((key, decrypt(text, key)))
    return results

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ''
    brute_results = []
    if request.method == 'POST':
        action = request.form.get('action')
        text = request.form.get('text', '')
        key = request.form.get('key', '')
        if action in ['encrypt', 'decrypt']:
            try:
                key = int(key)
                if not (1 <= key <= 25):
                    result = "Key must be between 1 and 25."
                else:
                    if action == 'encrypt':
                        result = encrypt(text, key)
                    else:
                        result = decrypt(text, key)
            except ValueError:
                result = "Key must be an integer."
        elif action == 'brute':
            brute_results = brute_force_decrypt(text)
    return render_template('index.html', result=result, brute_results=brute_results)

if __name__ == '__main__':
    app.run(debug=True)
