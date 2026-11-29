
from dataclasses import dataclass


@dataclass
class Board:
    width: float
    height: float


@dataclass
class Component:
    name: str
    x: float
    y: float
    width: float
    height: float


@dataclass
class Track:
    name: str
    x1: float
    y1: float
    x2: float
    y2: float
    width: float


@dataclass
class DesignRules:
    min_track_width: float = 0.20
    min_clearance: float = 0.50


@dataclass
class PCBDesign:
    board: Board
    components: list
    tracks: list
    rules: DesignRules
