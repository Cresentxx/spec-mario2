import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame
from src.engine.game_loop import GameLoop
from src.engine.renderer import Renderer
from src.engine.input import InputHandler
from src.engine.camera import Camera
from src.level.loader import LevelLoader
from src.level.tile_map import TileMap
from src.entities.player import Player, PowerState
from src.entities.enemy import Goomba, KoopaTroopa, PiranhaPlant
from src.entities.block import Block, BlockType, ContentType
from src.entities.item import Item, ItemType
from src.entities.platform import MovingPlatform
from src.game.game_state import GameState, GamePhase
from src.game.hud import HUD
from src.game.screens import ScreenManager
from src.sprites.tile_factory import create_tile_surfaces
from src.sprites.entity_factory import create_player_animator
from src.physics.constants import TILE_SIZE, PHYSICS_STEP

WINDOW_WIDTH = 768
WINDOW_HEIGHT = 720
NES_WIDTH = 256
NES_HEIGHT = 240
TITLE = "Super Mario Bros"
FPS = 60


class Game:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.renderer = Renderer(screen)
        self.input = InputHandler()
        self.game_state = GameState()
        self.hud = HUD()
        self.screens = ScreenManager()
        self.level_loader = LevelLoader()
        self.player: Player | None = None
        self.enemies: list = []
        self.blocks: list[Block] = []
        self.items: list[Item] = []
        self.tile_map: TileMap | None = None
        self.camera = Camera(0)
        self.tile_surfaces: dict[str, pygame.Surface] = {}
        self.tally_timer = 0
        self._world_clear = False
        self.tally_bonus = 0
        self.die_timer = 0
        self.timer_accumulator = 0.0

    def load_level(self, level_id: str) -> None:
        data = self.level_loader.load(level_id)
        self.tile_map = TileMap(data["tile_map"], data["tile_legend"])
        self.camera = Camera(self.tile_map.pixel_width)
        theme = self._get_theme(level_id)
        bg_color = data.get("background_color", list(self._get_bg_color(theme)))

        spawn = data["player_spawn"]
        spawn_x, spawn_y = spawn["x"] * TILE_SIZE, spawn["y"] * TILE_SIZE
        if self.player is None:
            self.player = Player(spawn_x, spawn_y)
        else:
            self.player.x = spawn_x
            self.player.y = spawn_y
            self.player.vx = 0
            self.player.vy = 0
            self.player.grounded = False
            self.player.flagpole_sliding = False
            self.player.alive = True
            self.player.power_state = PowerState.SMALL
            self.player.invincible = False
            self.player.invincible_timer = 0
            self.player.animator = create_player_animator(PowerState.SMALL)
            self.player._last_power_state = PowerState.SMALL

        self.enemies = []
        for e in data.get("enemies", []):
            ex, ey = e["x"] * TILE_SIZE, e["y"] * TILE_SIZE
            if e["type"] == "goomba":
                self.enemies.append(Goomba(ex, ey))
            elif e["type"] == "koopa_troopa":
                self.enemies.append(KoopaTroopa(ex, ey))
            elif e["type"] == "piranha_plant":
                self.enemies.append(PiranhaPlant(ex, ey))

        self.blocks = []
        for b in data.get("blocks", []):
            bt = BlockType.QUESTION
            ct = ContentType(b.get("content", "none"))
            self.blocks.append(Block(b["x"], b["y"], bt, ct))

        self.items = []
        self.pipes_data = data.get("pipes", [])
        self.platforms = []
        for pd in data.get("platforms", []):
            self.platforms.append(MovingPlatform(
                pd["x"] * TILE_SIZE, pd["y"] * TILE_SIZE,
                pd["path"], pd["range"][0], pd["range"][1], pd["speed"],
            ))
        self.tile_surfaces = create_tile_surfaces(self._get_theme(level_id))
        self.game_state.timer = data.get("time_limit", 400)
        self.timer_accumulator = 0.0
        self.game_state.checkpoint_active = False
        self.bg_color = tuple(bg_color)

    def update(self, dt: float) -> None:
        if self.game_state.game_phase == GamePhase.TITLE:
            return

        if self.game_state.game_phase == GamePhase.PAUSED:
            return

        if self.game_state.game_phase == GamePhase.DYING:
            self.die_timer -= 1
            if self.die_timer <= 0:
                self.game_state.game_phase = GamePhase.PLAYING
                if self.player:
                    self.player.respawn()
            return

        if self.game_state.game_phase == GamePhase.LEVEL_COMPLETE:
            self.tally_timer -= 1
            if self.tally_timer <= 0:
                if self.game_state.current_level >= 3:
                    self.game_state.game_phase = GamePhase.GAME_OVER
                    self._world_clear = True
                else:
                    self.game_state.advance_level()
                    if self.game_state.game_phase != GamePhase.GAME_OVER:
                        self.load_level(self.game_state.level_id())
                        self.game_state.game_phase = GamePhase.PLAYING
            return

        if self.game_state.game_phase == GamePhase.GAME_OVER:
            return

        if not self.player or not self.tile_map:
            return

        direction = 0
        if self.input.move_left:
            direction = -1
        elif self.input.move_right:
            direction = 1

        self.player.update(
            direction, self.input.run, self.input.jump,
            self.input.jump_pressed,
            self.tile_map.rows, self.tile_map.legend,
            dt=PHYSICS_STEP,
        )

        if self.tile_map:
            for enemy in self.enemies:
                if hasattr(enemy, "update"):
                    enemy.update(self.tile_map.rows, self.tile_map.legend, dt=PHYSICS_STEP)

        for platform in self.platforms:
            platform.update()

        for block in self.blocks:
            block.update()

        for item in self.items:
            if item.active:
                item.update(self.tile_map.rows, self.tile_map.legend, dt=PHYSICS_STEP)

        self._check_enemy_collisions()
        self._check_block_collisions()
        self._check_item_collisions()
        self._check_checkpoint()
        self._check_pipe_entry(data if 'data' in dir() else None)
        self._check_flagpole()

        self.timer_accumulator += PHYSICS_STEP
        if self.timer_accumulator >= 1.0:
            self.timer_accumulator -= 1.0
            self.game_state.timer -= 1
            if self.game_state.timer <= 0:
                self.game_state.timer = 0
                self.game_state.lose_life()
                self.die_timer = 60
                return

        if not self.player.alive:
            self.game_state.lose_life()
            self.die_timer = 120

        self.camera.follow(self.player.x)

    @staticmethod
    def _get_theme(level_id: str) -> str:
        if "1-2" in level_id or "underground" in level_id:
            return "underground"
        if "1-3" in level_id or "treetop" in level_id:
            return "treetop"
        return "overworld"

    @staticmethod
    def _get_bg_color(theme: str) -> tuple[int, int, int]:
        if theme == "underground":
            return (0, 0, 40)
        if theme == "treetop":
            return (104, 200, 252)
        return (104, 136, 252)

    def _check_enemy_collisions(self) -> None:
        if not self.player or not self.player.alive:
            return
        from src.entities.enemy import PiranhaPlant, PiranhaState, GoombaState
        pr = self.player.rect
        for enemy in self.enemies:
            if not enemy.active:
                continue
            if isinstance(enemy, PiranhaPlant) and enemy.state == PiranhaState.HIDDEN:
                continue
            if hasattr(enemy, "state") and isinstance(enemy.state, GoombaState) and enemy.state == GoombaState.SQUISHED:
                continue
            er = enemy.rect
            if (pr[0] < er[0] + er[2] and pr[0] + pr[2] > er[0] and
                    pr[1] < er[1] + er[3] and pr[1] + pr[3] > er[1]):
                if isinstance(enemy, PiranhaPlant):
                    self.player.take_damage()
                else:
                    prev_bottom = pr[1] + pr[3] - self.player.vy
                    overlap_top = pr[1] + pr[3] - er[1]
                    if self.player.vy > 0 and prev_bottom <= er[1] + overlap_top:
                        enemy.stomp()
                        self.player.vy = -5.0
                        self.game_state.add_score(100)
                    else:
                        self.player.take_damage()

    def _check_block_collisions(self) -> None:
        if not self.player or not self.player.alive or not self.tile_map:
            return
        px, py, pw, ph = self.player.rect
        player_top = py
        for block in self.blocks:
            bx = block.tile_x * TILE_SIZE
            by = block.tile_y * TILE_SIZE
            if (px < bx + TILE_SIZE and px + pw > bx and
                    player_top <= by + TILE_SIZE and player_top + ph > by):
                if self.player.vy < 0 and player_top <= by + TILE_SIZE:
                    is_super = self.player.power_state in (PowerState.SUPER, PowerState.FIRE)
                    content = block.hit_from_below(is_super)
                    self.player.vy = 0
                    if content:
                        self._spawn_item(content, block.tile_x, block.tile_y)
                        self.game_state.add_score(200)
                    if block.block_type == BlockType.QUESTION:
                        self.tile_map.set_tile_char(block.tile_x, block.tile_y, "U")

    def _spawn_item(self, content: ContentType, tx: int, ty: int) -> None:
        x, y = tx * TILE_SIZE, ty * TILE_SIZE
        if content == ContentType.COIN:
            self.game_state.add_coin()
            self.game_state.add_score(200)
        elif content == ContentType.SUPER_MUSHROOM:
            item = Item(x, y, ItemType.SUPER_MUSHROOM)
            item.start_emerge()
            self.items.append(item)
        elif content == ContentType.FIRE_FLOWER:
            item = Item(x, y, ItemType.FIRE_FLOWER)
            item.start_emerge()
            self.items.append(item)
        elif content == ContentType.STAR:
            item = Item(x, y, ItemType.STAR)
            item.start_emerge()
            self.items.append(item)
        elif content == ContentType.ONE_UP:
            item = Item(x, y, ItemType.ONE_UP_MUSHROOM)
            item.start_emerge()
            self.items.append(item)

    def _check_item_collisions(self) -> None:
        if not self.player or not self.player.alive:
            return
        pr = self.player.rect
        for item in self.items:
            if not item.active or item.emerging:
                continue
            ir = item.rect
            if (pr[0] < ir[0] + ir[2] and pr[0] + pr[2] > ir[0] and
                    pr[1] < ir[1] + ir[3] and pr[1] + pr[3] > ir[1]):
                item.collect()
                if item.item_type == ItemType.SUPER_MUSHROOM:
                    self.player.power_up(PowerState.SUPER)
                    self.game_state.add_score(1000)
                elif item.item_type == ItemType.FIRE_FLOWER:
                    self.player.power_up(PowerState.FIRE)
                    self.game_state.add_score(1000)
                elif item.item_type == ItemType.STAR:
                    self.player.invincible = True
                    self.player.invincible_timer = 600
                    self.game_state.add_score(1000)
                elif item.item_type == ItemType.ONE_UP_MUSHROOM:
                    self.game_state.lives += 1
                elif item.item_type == ItemType.COIN:
                    self.game_state.add_coin()
                    self.game_state.add_score(200)

    def _check_pipe_entry(self, level_data=None) -> None:
        if not self.player or not self.player.alive:
            return
        if not self.input.move_left and not self.input.move_right:
            return
        for pipe in self.pipes_data:
            if not pipe.get("warp_to"):
                continue
            pipe_x = pipe["x"] * TILE_SIZE
            pipe_y = pipe["y"] * TILE_SIZE
            pipe_w = 2 * TILE_SIZE
            pipe_h = pipe.get("height", 2) * TILE_SIZE
            if (pipe_x - 4 <= self.player.x <= pipe_x + pipe_w + 4 and
                    self.player.y + self.player.height >= pipe_y and
                    self.player.y < pipe_y + pipe_h):
                target = pipe["warp_to"]
                try:
                    self.load_level(target)
                    self.game_state.game_phase = GamePhase.PLAYING
                    return
                except FileNotFoundError:
                        pass

    def _check_checkpoint(self) -> None:
        if not self.player or not self.tile_map:
            return
        if not self.game_state.checkpoint_active:
            checkpoint_x = self.tile_map.width // 2 * TILE_SIZE
            if self.player.x >= checkpoint_x:
                self.game_state.checkpoint_active = True
                self.player.activate_checkpoint(checkpoint_x, self.player.y)

    def _check_flagpole(self) -> None:
        if not self.player or not self.tile_map:
            return
        flagpole_x = self.tile_map.width - 26
        if self.player.x >= flagpole_x * TILE_SIZE and not self.player.flagpole_sliding:
            self.player.start_flagpole()
            height_bonus = max(0, int((self.tile_map.height * TILE_SIZE - self.player.y) / TILE_SIZE * 100))
            self.game_state.add_score(height_bonus)
            self.tally_bonus = self.game_state.timer * 50
            self.game_state.add_score(self.tally_bonus)
            self.game_state.game_phase = GamePhase.LEVEL_COMPLETE
            self.tally_timer = 180

    def render(self) -> None:
        if self.game_state.game_phase == GamePhase.TITLE:
            self.renderer.clear((0, 0, 0))
            self.screens.render_title(self.renderer.buffer)
            self.renderer.flip()
            return

        if self.game_state.game_phase == GamePhase.GAME_OVER:
            self.renderer.clear((0, 0, 0))
            if self._world_clear:
                self.screens.render_world_clear(self.renderer.buffer)
            else:
                self.screens.render_game_over(self.renderer.buffer)
            self.renderer.flip()
            return

        bg = getattr(self, "bg_color", (92, 148, 252))
        self.renderer.clear(bg)

        if self.tile_map:
            self.tile_map.render(self.renderer, self.camera.x, self.tile_surfaces)

        if self.player and self.player.alive:
            sprite = self.player.get_sprite()
            if sprite:
                self.renderer.draw_sprite(sprite, self.player.x, self.player.y, self.camera.x)

        for enemy in self.enemies:
            if enemy.active:
                sprite = enemy.get_sprite()
                if sprite:
                    self.renderer.draw_sprite(sprite, enemy.x, enemy.y, self.camera.x)

        for item in self.items:
            if item.active:
                sprite = item.get_sprite()
                if sprite:
                    self.renderer.draw_sprite(sprite, item.x, item.y, self.camera.x)

        platform_surf = pygame.Surface((48, 8))
        platform_surf.fill((180, 100, 40))
        for platform in self.platforms:
            self.renderer.draw_sprite(platform_surf, platform.x, platform.y, self.camera.x)

        world_text = f"{self.game_state.current_world}-{self.game_state.current_level}"
        self.hud.render(
            self.renderer.buffer, self.game_state.score, self.game_state.coins,
            world_text, self.game_state.timer, self.game_state.lives,
            dt=PHYSICS_STEP,
        )

        if self.game_state.game_phase == GamePhase.PAUSED:
            self.screens.render_paused(self.renderer.buffer)

        if self.game_state.game_phase == GamePhase.LEVEL_COMPLETE:
            self.screens.render_level_tally(
                self.renderer.buffer, self.game_state.score,
                self.game_state.coins, self.tally_bonus,
            )

        self.renderer.flip()


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    game = Game(screen)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        game.input.update()

        if game.game_state.game_phase == GamePhase.TITLE:
            if game.input.start_pressed:
                game.player = None
                game.load_level("1-1")
                game.game_state.game_phase = GamePhase.PLAYING
        elif game.game_state.game_phase == GamePhase.GAME_OVER:
            if game.input.start_pressed:
                game.game_state.reset()
                game._world_clear = False
        elif game.game_state.game_phase == GamePhase.PLAYING:
            if game.input.pause_pressed:
                game.game_state.game_phase = GamePhase.PAUSED
        elif game.game_state.game_phase == GamePhase.PAUSED:
            if game.input.pause_pressed:
                game.game_state.game_phase = GamePhase.PLAYING

        if game.game_state.game_phase not in (GamePhase.TITLE,):
            game.update(PHYSICS_STEP)

        game.render()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
