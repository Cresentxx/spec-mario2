from enum import Enum
from src.physics.constants import TILE_SIZE


class BlockType(Enum):
    QUESTION = "question"
    BRICK = "brick"
    USED = "used"
    GROUND = "ground"
    HARD = "hard"


class ContentType(Enum):
    COIN = "coin"
    SUPER_MUSHROOM = "super_mushroom"
    FIRE_FLOWER = "fire_flower"
    STAR = "star"
    ONE_UP = "1up"
    NONE = "none"


class Block:
    def __init__(self, tile_x: int, tile_y: int, block_type: BlockType, content: ContentType = ContentType.NONE):
        self.tile_x = tile_x
        self.tile_y = tile_y
        self.block_type = block_type
        self.content = content
        self.hit = False
        self.bump_offset = 0.0
        self.bump_velocity = 0.0

    @property
    def world_x(self) -> float:
        return self.tile_x * TILE_SIZE

    @property
    def world_y(self) -> float:
        return self.tile_y * TILE_SIZE

    def hit_from_below(self, is_super: bool) -> ContentType | None:
        if self.hit:
            return None
        if self.block_type == BlockType.USED:
            return None
        if self.block_type == BlockType.GROUND or self.block_type == BlockType.HARD:
            return None

        if self.block_type == BlockType.QUESTION:
            self.hit = True
            self.bump_velocity = -3.0
            content = self.content
            self.content = ContentType.NONE
            return content

        if self.block_type == BlockType.BRICK:
            if is_super:
                return self._break()
            else:
                self.bump_velocity = -3.0
                return None
        return None

    def _break(self) -> ContentType:
        self.hit = True
        self.block_type = BlockType.USED
        return ContentType.NONE

    def update(self) -> None:
        if self.bump_velocity != 0:
            self.bump_offset += self.bump_velocity
            self.bump_velocity += 0.5
            if self.bump_offset >= 0:
                self.bump_offset = 0
                self.bump_velocity = 0
