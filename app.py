from flask import Flask, request, jsonify

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")
    if origin in ("http://localhost:8000", "http://127.0.0.1:8000"):
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers.add("Vary", "Origin")
    return response


def valid_request(data):
    return (
        isinstance(data, dict)
        and isinstance(data.get("id"), str)
        and isinstance(data.get("tags"), list)
        and all(isinstance(tag, str) for tag in data["tags"])
        and isinstance(data.get("tag"), str)
        and bool(data["tag"].strip())
    )


@app.post("/tags/add")
def add_tag():
    data = request.get_json(silent=True)
    if not valid_request(data):
        return jsonify({"error": "Invalid request"}), 400

    tags = data["tags"].copy()
    tag = data["tag"].strip()

    if tag not in tags:
        tags.append(tag)

    return jsonify({"id": data["id"], "tags": tags}), 200


@app.post("/tags/remove")
def remove_tag():
    data = request.get_json(silent=True)
    if not valid_request(data):
        return jsonify({"error": "Invalid request"}), 400

    tag = data["tag"].strip()
    tags = [item for item in data["tags"] if item != tag]

    return jsonify({"id": data["id"], "tags": tags}), 200


if __name__ == "__main__":
    app.run(port=5002, debug=False)