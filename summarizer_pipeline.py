"""
summarizer_pipeline.py
======================
Reusable workflow for fetching a YouTube transcript and generating analysis.
"""

from dataclasses import dataclass

from agents.action_agent import ActionAgent
from agents.notes_agent import NotesAgent
from agents.summary_agent import SummaryAgent
from agents.transcript_agent import TranscriptAgent
from utils.youtube_utils import extract_video_id, validate_youtube_url


@dataclass
class SummaryResult:
    """Structured result returned by the summarizer workflow."""

    video_id: str
    word_count: int
    summary: str
    notes: str
    takeaways: str
    action_items: str


class SummarizerError(Exception):
    """Raised when the summarizer workflow cannot complete."""


def summarize_youtube_video(url: str) -> SummaryResult:
    """
    Run the full YouTube summarizer workflow for a URL.

    Args:
        url: YouTube video URL.

    Returns:
        SummaryResult with all generated sections.

    Raises:
        SummarizerError: If the URL or transcript is unavailable.
    """
    if not validate_youtube_url(url):
        raise SummarizerError("Please enter a valid YouTube video URL.")

    video_id = extract_video_id(url)
    if not video_id:
        raise SummarizerError("Could not extract the YouTube video ID.")

    transcript_agent = TranscriptAgent()
    transcript = transcript_agent.get_transcript(video_id)

    if not transcript:
        raise SummarizerError(
            "Transcript is empty or unavailable for this video. Try a video with captions enabled."
        )

    summary_agent = SummaryAgent()
    notes_agent = NotesAgent()
    action_agent = ActionAgent()

    summary = summary_agent.generate_summary(transcript)
    notes = notes_agent.generate_notes(transcript)
    takeaways, action_items = action_agent.extract_takeaways_and_actions(transcript)

    return SummaryResult(
        video_id=video_id,
        word_count=len(transcript.split()),
        summary=summary,
        notes=notes,
        takeaways=takeaways,
        action_items=action_items,
    )
