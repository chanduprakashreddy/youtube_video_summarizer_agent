"""
YouTube Video Summarizer Agent
================================
Main entry point. Orchestrates the full workflow:
  1. Accept YouTube URL from terminal
  2. Fetch transcript
  3. Generate summary, notes, key takeaways, and action items
  4. Display formatted output
"""

import sys

from summarizer_pipeline import SummarizerError, summarize_youtube_video


# ─────────────────────────── helpers ────────────────────────────

def print_section(title: str, content: str) -> None:
    """Print a neatly bordered section to the terminal."""
    border = "=" * 60
    print(f"\n{border}")
    print(f"  {title}")
    print(f"{border}")
    print(content.strip())


def get_url_from_user() -> str:
    """Prompt the user to enter a YouTube URL and return it."""
    print("\n" + "=" * 60)
    print("   🎬  YouTube Video Summarizer Agent")
    print("=" * 60)
    url = input("\nEnter YouTube Video URL: ").strip()
    if not url:
        print("\n[ERROR] No URL provided. Exiting.")
        sys.exit(1)
    return url


# ─────────────────────────── main ───────────────────────────────

def main() -> None:
    """Run the full summarizer pipeline."""

    # ── Step 1: Get URL ───────────────────────────────────────────
    url = get_url_from_user()

    # ── Step 2: Run summarizer pipeline ───────────────────────────
    print("\n⏳  Fetching transcript and running AI agents...")
    try:
        result = summarize_youtube_video(url)
    except SummarizerError as exc:
        print(f"\n[ERROR] {exc}")
        sys.exit(1)

    print(f"✅  Video ID detected: {result.video_id}")
    print(f"✅  Transcript fetched successfully! ({result.word_count} words)")

    # ── Step 3: Display formatted output ─────────────────────────
    print_section("VIDEO SUMMARY", result.summary)
    print_section("DETAILED NOTES", result.notes)
    print_section("KEY TAKEAWAYS", result.takeaways)
    print_section("ACTION ITEMS", result.action_items)

    print("\n" + "=" * 60)
    print("   ✅  Analysis complete!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
