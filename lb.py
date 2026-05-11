from flask import Flask, request
import requests
import threading

app = Flask(__name__)

workers = [
    "http://worker1:5000",
    "http://worker2:5000"
]

current = 0
lock = threading.Lock()


@app.route("/", defaults={"path": ""}, methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
@app.route("/<path:path>", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def proxy(path):

    global current

    # Round Robin thread-safe
    with lock:
        target = workers[current]
        current = (current + 1) % len(workers)

    url = f"{target}/{path}"

    try:
        resp = requests.request(
            method=request.method,
            url=url,
            headers={k: v for k, v in request.headers if k != "Host"},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False,
            timeout=3
        )

        excluded_headers = [
            "content-encoding",
            "content-length",
            "transfer-encoding",
            "connection"
        ]

        headers = [
            (name, value)
            for name, value in resp.headers.items()
            if name.lower() not in excluded_headers
        ]

        return resp.content, resp.status_code, headers

    except requests.exceptions.RequestException:
        return "Worker indisponível", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)