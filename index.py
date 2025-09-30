from flask import Flask, request, jsonify

app = Flask(__name__)

# একটা ডামি database-like structure
likes_db = {}

@app.route("/like", methods=["POST"])
def add_like():
    data = request.json
    uid = data.get("uid")
    if not uid:
        return jsonify({"error": "UID is required"}), 400

    # আগে থেকে থাকলে increment, নাহলে set 1
    likes_db[uid] = likes_db.get(uid, 0) + 1

    return jsonify({
        "message": "Like added successfully",
        "uid": uid,
        "total_likes": likes_db[uid]
    })

@app.route("/likes/<uid>", methods=["GET"])
def get_likes(uid):
    return jsonify({
        "uid": uid,
        "total_likes": likes_db.get(uid, 0)
    })

# Local test only
if __name__ == "__main__":
    app.run(debug=True)
