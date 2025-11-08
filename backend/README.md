# FocuSynth Backend

This FastAPI application acts as a proxy for AI models used in FocuSynth.
It will run Whisper locally to convert voice logs to text and then send
that text to GPT-4o for summarization.

Currently the `/summary` endpoint simply returns a placeholder summary.
