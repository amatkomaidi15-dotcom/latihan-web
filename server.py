from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/kirim", methods=["POST"])
def kirim():
    data = request.json
    nama = data["nama"]
    return jsonify({
        "pesan": f"Halo {nama}, ini balasan dari Python 🧠"
    })

if __name__ == "__main__":
    app.run(debug=True)

