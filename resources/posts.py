from flask import request, jsonify, session
from server.config import app, db
from server.models import Post



@app.route("/posts", methods=["GET"])
def get_posts():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    page = request.args.get("page", 1, type=int)
    per_page = 5

    posts = Post.query.filter_by(user_id=user_id).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        "posts": [
            {
                "id": post.id,
                "title": post.title,
                "content": post.content
            }
            for post in posts.items
        ],
        "page": posts.page,
        "pages": posts.pages,
        "total": posts.total
    }), 200



@app.route("/posts", methods=["POST"])
def create_post():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()

    if not data:
      return jsonify({"error":"No data provided"}),400

    post = Post(
        title=data["title"],
        content=data["content"],
        user_id=user_id
    )

    if "title" not in data:
      return jsonify({"error":"Title required"}),400

    db.session.add(post)
    db.session.commit()

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content}), 201


    







@app.route("/posts/<int:id>", methods=["PATCH"])
def update_post(id):

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    post = Post.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not post:
        return jsonify({"error": "Post not found"}), 404

    data = request.get_json()

    if "title" in data:
        post.title = data["title"]

    if "content" in data:
        post.content = data["content"]

    db.session.commit()

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content
    }), 200



@app.route("/posts/<int:id>", methods=["DELETE"])
def delete_post(id):

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Unauthorized"}), 401

    post = Post.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not post:
        return jsonify({"error": "Post not found"}), 404

    db.session.delete(post)
    db.session.commit()

    return jsonify({
        "message": "Post deleted successfully"
    }), 200