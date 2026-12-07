"""
Stage 2 Template: Data Adapter Interface (`src/adapters.py`).
Decouples raw dataset schemas (CSV, Excel, SQLite, GeoPackage, Synthetic) from modeling code.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class ColumnMapping:
    """Map arbitrary raw column names to canonical model fields."""

    entity_id: str | None = "entity_id"
    timestamp: str = "timestamp"
    target: str = "target"
    covariates: dict[str, str] = field(default_factory=dict)


class BaseDataAdapter(ABC):
    """Implement this interface for existing proxy data, synthetic benchmarks, and future real data."""

    @abstractmethod
    def load(self) -> Any:
        """Return canonical preprocessed table/object ready for the modeling pipeline."""
