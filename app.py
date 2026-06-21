from flask import Flask, request , jsonify
from main import User
app = Flask(__name__)

@app.route('/user', methods=['POST'])
def user():
    data = request.get_json()
    user = User(**data)
    return jsonify({"message": f"user created: {user}"}), 201


if __name__ == '__main__':
    app.run(debug=True)