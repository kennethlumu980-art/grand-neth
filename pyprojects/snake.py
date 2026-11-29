"""Simple Pygame window setup."""

try:
    import pygame  # type: ignore[import-not-found]
except ImportError as exc:
    raise SystemExit(
        "pygame is not installed. Install it with: python -m pip install pygame"
    ) from exc
pygame.init()  # pylint: disable=no-member

screen = pygame.display.set_mode((800,600))
while True:
    for event in pygame.event.get():
        if event.type == getattr(pygame, "QUIT"):
            break

    pygame.display.flip()    