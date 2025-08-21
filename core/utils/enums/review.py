from .base import BaseEnum


class SentimentLabel(BaseEnum):
    """sentiment label  options"""

    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"