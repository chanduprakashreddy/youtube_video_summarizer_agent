"""
app.py
======
Flask website for the YouTube Video Summarizer Agent.
"""

from flask import Flask, jsonify, render_template, request

from summarizer_pipeline import SummarizerError, summarize_youtube_video


app = Flask(__name__)


@app.get("/")
def index():
    """Render the main web interface."""
    return render_template("index.html")


@app.post("/summarize")
def summarize():
    """Summarize a YouTube video and return JSON results."""
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()

    try:
        result = summarize_youtube_video(url)
    except SummarizerError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        return jsonify({"error": f"Something went wrong: {exc}"}), 500

    return jsonify(
        {
            "video_id": result.video_id,
            "word_count": result.word_count,
            "summary": result.summary,
            "notes": result.notes,
            "takeaways": result.takeaways,
            "action_items": result.action_items,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
