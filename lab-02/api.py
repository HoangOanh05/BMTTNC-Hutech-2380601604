from flask import Flask, request,jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()

@app.route("/api/transposition/encrypt", methods= ["POST"])
def transposition_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = data['key']

    encrypted_text = transposition_cipher.encrypt(plain_text, key)
    return jsonify({'encrypted_text':encrypted_text})

@app.route("/api/transposition/decrypt", methods= ["POST"])
def transposition_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = data['key']
    decrypted_text = transposition_cipher.decrypt(cipher_text, key)
    return jsonify({'decrypted_text':decrypted_text})


if __name__=="__main__":
    app.run(host="0.0.0.0", port = 5000, debug = True)
