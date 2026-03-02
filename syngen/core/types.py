# syngen/core/types.py
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class GenerationRequest:
    """
    High-level request for synthetic data generation.
    """
    schema: Dict[str, str]     # column_name -> type (later formalized)
    num_rows: int
    model: str
    temperature: float = 0.7


@dataclass
class GenerationResult:
    """
    Output from the generator.
    """
    rows: List[Dict[str, Any]]
    raw_response: Any