"""Cached loading helpers for sprites, sound effects, and fonts."""

from pathlib import Path

import pygame


ASSET_DIR = Path(__file__).resolve().parent.parent / "assets"

_sprite_cache: dict[Path, pygame.Surface] = {}
_scaled_sprite_cache: dict[tuple[Path, tuple[int, int]], pygame.Surface] = {}
_sound_cache: dict[Path, pygame.mixer.Sound] = {}
_font_cache: dict[tuple[str | None, int, bool, bool], pygame.font.Font] = {}


def _asset_path(path: str | Path) -> Path:
    """Resolve relative asset names beneath the project's assets directory."""
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = ASSET_DIR / candidate
    return candidate.resolve()


def load_sprite(
    path: str | Path,
    size: tuple[int, int] | None = None,
) -> pygame.Surface:
    """Load a sprite, optionally scaling it to ``(width, height)``.

    Relative paths are resolved beneath :data:`ASSET_DIR`. Loaded and scaled
    surfaces are cached; callers should treat the returned surface as shared.
    """
    resolved_path = _asset_path(path)
    if resolved_path not in _sprite_cache:
        image = pygame.image.load(str(resolved_path))
        if pygame.display.get_surface() is not None:
            image = image.convert_alpha()
        _sprite_cache[resolved_path] = image

    if size is None:
        return _sprite_cache[resolved_path]
    if len(size) != 2 or any(dimension <= 0 for dimension in size):
        raise ValueError("Sprite size must contain two positive dimensions.")

    cache_key = (resolved_path, size)
    if cache_key not in _scaled_sprite_cache:
        _scaled_sprite_cache[cache_key] = pygame.transform.scale(
            _sprite_cache[resolved_path],
            size,
        )
    return _scaled_sprite_cache[cache_key]


def load_sound(path: str | Path) -> pygame.mixer.Sound:
    """Load and cache a sound effect from an asset path."""
    resolved_path = _asset_path(path)
    if resolved_path not in _sound_cache:
        _sound_cache[resolved_path] = pygame.mixer.Sound(str(resolved_path))
    return _sound_cache[resolved_path]


def play_sound(
    path: str | Path,
    *,
    loops: int = 0,
    volume: float = 1.0,
) -> pygame.mixer.Channel | None:
    """Play a cached sound effect and return its channel, if one is available."""
    if not 0.0 <= volume <= 1.0:
        raise ValueError("Sound volume must be between 0.0 and 1.0.")

    channel = load_sound(path).play(loops=loops)
    if channel is not None:
        channel.set_volume(volume)
    return channel


def get_font(
    size: int,
    font_name: str | None = None,
    *,
    bold: bool = False,
    italic: bool = False,
) -> pygame.font.Font:
    """Return a cached system font, using Pygame's default when unnamed."""
    if size <= 0:
        raise ValueError("Font size must be a positive integer.")

    cache_key = (font_name, size, bold, italic)
    if cache_key not in _font_cache:
        if not pygame.font.get_init():
            pygame.font.init()
        _font_cache[cache_key] = pygame.font.SysFont(
            font_name,
            size,
            bold=bold,
            italic=italic,
        )
    return _font_cache[cache_key]


def clear_cache() -> None:
    """Forget cached assets and fonts."""
    _sprite_cache.clear()
    _scaled_sprite_cache.clear()
    _sound_cache.clear()
    _font_cache.clear()