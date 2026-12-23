from pydantic import BaseModel
from typing import List, Optional


class PageItem(BaseModel):
    label: str
    subtext: Optional[str] = ""


class StudioPage(BaseModel):
    title: str
    instructions: str
    layout: str  # "tracing" | "planner" | "photo_album" | "journal"
    items: List[PageItem]


class DigitalProduct(BaseModel):
    title: str
    subtitle: str
    pages: List[StudioPage]
