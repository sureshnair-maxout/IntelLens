from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class Evidence:

    source: str

    data: Any


@dataclass
class DecisionContext:

    entity_a: str

    entity_b: str

    evidence: List[Evidence] = field(default_factory=list)

    report: Dict = field(default_factory=dict)