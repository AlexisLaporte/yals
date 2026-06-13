from __future__ import annotations
from dataclasses import dataclass
from enum import Enum


class UnitType(Enum):
    PEASANT = "peasant"
    SPEARMAN = "spearman"
    KNIGHT = "knight"
    BARON = "baron"
    CASTLE = "castle"  # Static defense, no upkeep


UNIT_STATS = {
    UnitType.PEASANT: {"strength": 1, "cost": 10, "upkeep": 2, "buyable": True},
    UnitType.SPEARMAN: {"strength": 2, "cost": None, "upkeep": 6, "buyable": False},
    UnitType.KNIGHT: {"strength": 3, "cost": None, "upkeep": 18, "buyable": False},
    UnitType.BARON: {"strength": 4, "cost": None, "upkeep": 54, "buyable": False},
    UnitType.CASTLE: {"strength": 2, "cost": 15, "upkeep": 0, "buyable": True},
}

# Merge by combined strength: 1+1=2 (spearman), 1+2=3 (knight), 2+2=4 or 1+3=4 (baron)
STRENGTH_TO_UNIT = {
    2: UnitType.SPEARMAN,
    3: UnitType.KNIGHT,
    4: UnitType.BARON,
}


@dataclass
class Unit:
    type: UnitType
    owner: int
    has_moved: bool = False

    @property
    def strength(self) -> int:
        return UNIT_STATS[self.type]["strength"]

    @property
    def cost(self) -> int:
        return UNIT_STATS[self.type]["cost"]

    @property
    def upkeep(self) -> int:
        return UNIT_STATS[self.type]["upkeep"]

    @property
    def is_mobile(self) -> bool:
        """Castles cannot move."""
        return self.type != UnitType.CASTLE

    def can_kill(self, other: Unit) -> bool:
        """Returns True if this unit can kill the other unit."""
        return self.strength > other.strength

    def can_merge_with(self, other: Unit) -> bool:
        """Returns True if units can merge (combined strength gives valid unit)."""
        if self.owner != other.owner:
            return False
        if not self.is_mobile or not other.is_mobile:
            return False  # Castles can't merge
        combined = self.strength + other.strength
        return combined in STRENGTH_TO_UNIT

    @classmethod
    def merge(cls, u1: Unit, u2: Unit) -> Unit | None:
        """Merge two units based on combined strength."""
        if not u1.can_merge_with(u2):
            return None
        combined = u1.strength + u2.strength
        new_type = STRENGTH_TO_UNIT.get(combined)
        if new_type is None:
            return None
        return Unit(type=new_type, owner=u1.owner, has_moved=True)

    def reset_for_turn(self):
        """Reset unit state at start of turn."""
        self.has_moved = False

    def to_dict(self) -> dict:
        return {
            "type": self.type.value,
            "owner": self.owner,
            "strength": self.strength,
            "has_moved": self.has_moved,
        }

    @classmethod
    def from_dict(cls, data: dict) -> Unit:
        return cls(
            type=UnitType(data["type"]),
            owner=data["owner"],
            has_moved=data.get("has_moved", False),
        )

    def __str__(self) -> str:
        symbols = {
            UnitType.PEASANT: "P",
            UnitType.SPEARMAN: "S",
            UnitType.KNIGHT: "K",
            UnitType.BARON: "B",
            UnitType.CASTLE: "C",
        }
        return f"{symbols[self.type]}{self.owner}"
