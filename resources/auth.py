from flask import request, jsonify, session
from server.config import app, db
from server.models import User
from datetime import datetime



@app.route("/signup", methods=["POST"])
@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    print(data)

    if not data:
        return jsonify({"error": "No data provided"}), 400

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "Username already exists"}), 409

    user = User(
        username=data["username"])

    user.password_hash = data["password"]

    db.session.add(user)
    db.session.commit()

    session["user_id"] = user.id

    return jsonify({
        "id": user.id,
        "username": user.username
        # "email": user.email
    }), 201



@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    user = User.query.filter_by(username=data["username"]).first()

    if user and user.authenticate(data["password"]):

        session["user_id"] = user.id

        return jsonify({
            "id": user.id,
            "username": user.username
            # "email": user.email
        }), 200

    return jsonify({"error": "Invalid username or password"}), 401



@app.route("/authorized", methods=["GET"])
def authorized():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    user = User.query.get(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "username": user.username
        # "email": user.email
    }), 200



@app.route("/logout", methods=["DELETE"])
def logout():

    session.pop("user_id", None)

    return jsonify({
        "message": "Logged out successfully"
    }), 200



@app.route("/check_session", methods=["GET"])
def check_session():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    user = User.query.get(user_id)

    return jsonify({
        "id": user.id,
        "username": user.username
        # "email": user.email
    }), 200