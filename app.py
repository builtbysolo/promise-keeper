"""The Promise Keeper - Hack-mas 2026.

Records a promise with a deadline and grades it from evidence timestamps
instead of self-report: kept, late, broken, or still pending.
Evidence itself is fetched through a Sprites connector (GitHub) from
inside the Sprite; this service owns the grading rule and demo surface.
"""
import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs


def parse_time(value):
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def grade(deadline, evidence_at=None, now=None):
    """Grade one promise. All inputs are ISO-8601 strings."""
    due = parse_time(deadline)
    evidence = parse_time(evidence_at)
    moment = parse_time(now) or datetime.now(timezone.utc)
    if evidence is not None:
        verdict = "kept" if evidence <= due else "late"
    elif moment > due:
        verdict = "broken"
    else:
        verdict = "pending"
    return {
        "verdict": verdict,
        "deadline": deadline,
        "evidence_at": evidence_at,
        "checked_at": moment.isoformat(),
    }


DEMO_PROMISES = [
    {"promise": "Ship the first commit during Hack-mas",
     "deadline": "2026-12-27T00:00:00Z",
     "evidence": "GitHub commit 1f369a5, 2026-12-26",
     **grade("2026-12-27T00:00:00Z", "2026-12-26T09:34:29Z",
             "2026-12-31T00:00:00Z")},
    {"promise": "Submit the Hack-mas entry",
     "deadline": "2027-01-02T07:59:59Z",
     "evidence": None,
     **grade("2027-01-02T07:59:59Z", None, "2026-12-31T00:00:00Z")},
]


class Handler(BaseHTTPRequestHandler):
    def _send(self, payload, status=200):
        body = json.dumps(payload, indent=2).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/demo":
            self._send({"service": "promise-keeper", "demo": True,
                        "promises": DEMO_PROMISES})
        elif url.path == "/grade":
            q = parse_qs(url.query)
            if "deadline" not in q:
                self._send({"error": "deadline query parameter required"}, 400)
                return
            self._send(grade(q["deadline"][0],
                             q.get("evidence_at", [None])[0],
                             q.get("now", [None])[0]))
        else:
            self._send({"service": "promise-keeper", "status": "ok",
                        "endpoints": ["/demo",
                                      "/grade?deadline=<ISO>&evidence_at=<ISO>"]})

    def do_POST(self):
        if urlparse(self.path).path != "/grade":
            self._send({"error": "not found"}, 404)
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(grade(data["deadline"], data.get("evidence_at"),
                             data.get("now")))
        except (KeyError, ValueError) as exc:
            self._send({"error": str(exc)}, 400)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
