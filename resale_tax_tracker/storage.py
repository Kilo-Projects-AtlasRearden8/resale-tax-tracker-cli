"""Local JSON storage for sales, filings, and remittances."""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field
from typing import Any


DEFAULT_PATH = os.path.join(os.getcwd(), "resale_tax_data.json")


@dataclass
class Sale:
    id: int
    state: str
    amount: float
    tax_collected: float
    date: str
    marketplace: str = "other"
    notes: str = ""


@dataclass
class Filing:
    id: int
    state: str
    due_date: str
    period: str = ""
    notes: str = ""


@dataclass
class Remittance:
    id: int
    state: str
    amount: float
    date: str
    confirmation: str = ""


@dataclass
class Store:
    sales: list[Sale] = field(default_factory=list)
    filings: list[Filing] = field(default_factory=list)
    remittances: list[Remittance] = field(default_factory=list)

    def to_dict(self) -> dict[str, list[dict[str, Any]]]:
        return {
            "sales": [asdict(s) for s in self.sales],
            "filings": [asdict(f) for f in self.filings],
            "remittances": [asdict(r) for r in self.remittances],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Store":
        return cls(
            sales=[Sale(**s) for s in data.get("sales", [])],
            filings=[Filing(**f) for f in data.get("filings", [])],
            remittances=[Remittance(**r) for r in data.get("remittances", [])],
        )


class Storage:
    def __init__(self, path: str = DEFAULT_PATH) -> None:
        self.path = path

    def load(self) -> Store:
        if not os.path.exists(self.path):
            return Store()
        with open(self.path, "r", encoding="utf-8") as fh:
            content = fh.read().strip()
        if not content:
            return Store()
        data = json.loads(content)
        return Store.from_dict(data)

    def save(self, store: Store) -> None:
        directory = os.path.dirname(self.path) or "."
        os.makedirs(directory, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(store.to_dict(), fh, indent=2)

    def next_id(self, items: list[Any]) -> int:
        return max([getattr(i, "id", 0) for i in items], default=0) + 1

    def add_sale(self, store: Store, sale: Sale) -> Store:
        sale.id = self.next_id(store.sales)
        store.sales.append(sale)
        self.save(store)
        return store

    def add_filing(self, store: Store, filing: Filing) -> Store:
        filing.id = self.next_id(store.filings)
        store.filings.append(filing)
        self.save(store)
        return store

    def add_remittance(self, store: Store, remittance: Remittance) -> Store:
        remittance.id = self.next_id(store.remittances)
        store.remittances.append(remittance)
        self.save(store)
        return store
