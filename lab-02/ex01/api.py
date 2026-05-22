from cipher.vigenere import VigenereCipher

#from flask import Flask, request,jsonify
#from cipher.caesar import CaesarCipher
#app = Flask(__name__)

#caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher

@app.route("/api/vigenere/encrypt", methods= ["POST"])
def vigenere_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = int(data['key'])
    encrypted_text = vigenere_cipher.vigenere_text(plain_text, key)
    return jsonify({'encrypted_message':encrypted_text})

@app.route("/api/vigenere/decrypt", methods= ["POST"])
def vigenere_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = int(data['key'])
    decrypted_text = vigenere_cipher.vigenere_text(cipher_text, key)
    return jsonify({'decrypted_message':decrypted_text})


if __name__=="__main__":
    app.run(host="0.0.0.0", port = 5000, debug = True)
