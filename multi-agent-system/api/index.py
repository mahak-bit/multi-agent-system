"""
Flask app exposing the Researcher -> Writer -> Reviewer pipeline over HTTP.
Deployed on Vercel as a Python serverless function; also runnable locally
with `flask --app api.index run`.
"""

import os
import sys

from flask import Flask, jsonify, request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.orchestrator import Orchestrator  # noqa: E402

app = Flask(__name__)

INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Multi-Agent System</title>
<style>
  body { font-family: -apple-system, system-ui, sans-serif; max-width: 720px; margin: 3rem auto; padding: 0 1rem; color: #1a1a1a; }
  h1 { font-size: 1.4rem; }
  textarea { width: 100%; min-height: 100px; font: inherit; padding: 0.6rem; box-sizing: border-box; }
  button { margin-top: 0.75rem; padding: 0.6rem 1.2rem; font: inherit; cursor: pointer; }
  pre { white-space: pre-wrap; background: #f4f4f4; padding: 1rem; border-radius: 6px; margin-top: 1.5rem; }
  #status { color: #666; margin-top: 0.75rem; }
</style>
</head>
<body>
<h1>Multi-Agent System</h1>
<p>Researcher &rarr; Writer &rarr; Reviewer. Give the team a task.</p>
<textarea id="task" placeholder="Explain why the sky is blue in a way a 10-year-old would understand"></textarea>
<br>
<button id="run">Run</button>
<div id="status"></div>
<pre id="result" hidden></pre>
<script>
const btn = document.getElementById('run');
const statusEl = document.getElementById('status');
const resultEl = document.getElementById('result');
btn.addEventListener('click', async () => {
  const task = document.getElementById('task').value.trim();
  if (!task) return;
  btn.disabled = true;
  statusEl.textContent = 'Running Researcher -> Writer -> Reviewer... this can take a bit.';
  resultEl.hidden = true;
  try {
    const res = await fetch('/api/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ task }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Request failed');
    resultEl.textContent = data.result;
    resultEl.hidden = false;
    statusEl.textContent = '';
  } catch (err) {
    statusEl.textContent = 'Error: ' + err.message;
  } finally {
    btn.disabled = false;
  }
});
</script>
</body>
</html>
"""


@app.get("/")
def index():
    return INDEX_HTML


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "api_key_configured": bool(os.environ.get("ANTHROPIC_API_KEY"))})


@app.post("/api/run")
def run():
    payload = request.get_json(silent=True) or {}
    task = (payload.get("task") or "").strip()
    if not task:
        return jsonify({"error": "Missing required field: task"}), 400

    try:
        orchestrator = Orchestrator(verbose=False)
        result = orchestrator.run(task)
    except RuntimeError as exc:
        return jsonify({"error": str(exc)}), 500
    except Exception as exc:  # noqa: BLE001 - surface upstream API errors to the caller
        return jsonify({"error": f"Agent pipeline failed: {exc}"}), 502

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)
