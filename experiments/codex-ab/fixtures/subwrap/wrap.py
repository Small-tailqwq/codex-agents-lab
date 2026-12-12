"""Break subtitle cues into display lines."""
from config import MAX_WIDTH


def fits(text):
    """True when the cue fits on one line. MAX_WIDTH is a character count."""
    return len(text) <= MAX_WIDTH


def wrap(text):
    """Return the display lines for one cue."""
    if fits(text):
        return [text]
    return [text[start:start + MAX_WIDTH] for start in range(0, len(text), MAX_WIDTH)]
