# Contributing

Thanks for your interest in Text to Slide Outline Agent.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for outline format, presentation controls, or export changes.
- A missing package or key must be a clear setup error, never a mock outline saved as success.
- Add tests for empty, oversized, invalid encoding, and malformed model replies.
- Never commit real API keys or private transcripts in fixtures. Use synthetic text.
