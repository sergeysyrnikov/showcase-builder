from dataclasses import dataclass


@dataclass
class ListOffersCommand:
    limit: int = 50
    offset: int = 0
