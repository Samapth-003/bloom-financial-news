from collections import Counter

from pydantic import Field

from .runtime import BaseRecord, Short


class Record(BaseRecord):
    title: str = Field(min_length=1, max_length=240)
    category: Short
    country: str = Field(pattern=r"^[A-Z]{2}$")
    body: str = Field(min_length=1)


def analyze(rows):
    return {
        dimension: dict(Counter(getattr(r, dimension) for r in rows))
        for dimension in ("entity", "country", "category", "source")
    }
