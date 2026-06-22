from dataclasses import dataclass


@dataclass
class GetShowcaseCommand:
    slug: str


@dataclass
class ListShowcasesCommand:
    limit: int = 100
    offset: int = 0
