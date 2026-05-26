from src.physics.constants import TILE_SIZE


def get_tile_rect(tile_x: int, tile_y: int) -> tuple[float, float, float, float]:
    x = tile_x * TILE_SIZE
    y = tile_y * TILE_SIZE
    return (x, y, TILE_SIZE, TILE_SIZE)


def rect_overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> bool:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


def get_overlapping_tiles(
    rect: tuple[float, float, float, float],
) -> list[tuple[int, int]]:
    x, y, w, h = rect
    left = int(x // TILE_SIZE)
    right = int((x + w - 1) // TILE_SIZE)
    top = int(y // TILE_SIZE)
    bottom = int((y + h - 1) // TILE_SIZE)
    tiles = []
    for ty in range(top, bottom + 1):
        for tx in range(left, right + 1):
            tiles.append((tx, ty))
    return tiles


def is_solid(tile_type: str) -> bool:
    return tile_type in (
        "ground",
        "brick",
        "question_block",
        "used_block",
        "hard_block",
        "pipe_top_left",
        "pipe_top_right",
        "pipe_body_left",
        "pipe_body_right",
    )


def resolve_x(
    entity_rect: tuple[float, float, float, float],
    tile_map: list[list[str]],
    tile_legend: dict[str, str],
) -> tuple[float, float, float, float]:
    x, y, w, h = entity_rect
    for tx, ty in get_overlapping_tiles(entity_rect):
        if ty < 0 or ty >= len(tile_map):
            continue
        if tx < 0 or tx >= len(tile_map[ty]):
            continue
        tile_char = tile_map[ty][tx]
        tile_type = tile_legend.get(tile_char, "air")
        if not is_solid(tile_type):
            continue
        tile_rect = get_tile_rect(tx, ty)
        tr_x, tr_y, tr_w, tr_h = tile_rect
        if x + w > tr_x and x < tr_x + tr_w:
            if x < tr_x:
                x = tr_x - w
            else:
                x = tr_x + tr_w
    return (x, y, w, h)


def resolve_y(
    entity_rect: tuple[float, float, float, float],
    tile_map: list[list[str]],
    tile_legend: dict[str, str],
) -> tuple[float, float, float, float, bool]:
    x, y, w, h = entity_rect
    grounded = False
    for tx, ty in get_overlapping_tiles(entity_rect):
        if ty < 0 or ty >= len(tile_map):
            continue
        if tx < 0 or tx >= len(tile_map[ty]):
            continue
        tile_char = tile_map[ty][tx]
        tile_type = tile_legend.get(tile_char, "air")
        if not is_solid(tile_type):
            continue
        tile_rect = get_tile_rect(tx, ty)
        tr_x, tr_y, tr_w, tr_h = tile_rect
        if y + h > tr_y and y < tr_y + tr_h:
            if y < tr_y:
                y = tr_y - h
                grounded = True
            else:
                y = tr_y + tr_h
    return (x, y, w, h, grounded)


def get_tile_at(
    tile_map: list[list[str]], tile_legend: dict[str, str], tile_x: int, tile_y: int
) -> str:
    if tile_y < 0 or tile_y >= len(tile_map):
        return "air"
    if tile_x < 0 or tile_x >= len(tile_map[tile_y]):
        return "air"
    return tile_legend.get(tile_map[tile_y][tile_x], "air")
