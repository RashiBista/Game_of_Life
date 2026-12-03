
"""Earth-themed HUD and clickable controls for Cell Architect."""

import pygame

from game.config import COLORS, BOARD_WIDTH, HUD_HEIGHT


# Button positions: shared by drawing and click detection.
BUTTONS = {
    "play": pygame.Rect(18, 76, 104, 42),
    "step": pygame.Rect(132, 76, 84, 42),
    "reset": pygame.Rect(226, 76, 88, 42),
    "clear_cells": pygame.Rect(324, 76, 112, 42),
    "clear_walls": pygame.Rect(446, 76, 112, 42),
    "speed_down": pygame.Rect(578, 78, 36, 38),
    "speed_up": pygame.Rect(704, 78, 36, 38),
}


def hud_action_at(position: tuple[int, int]) -> str | None:
    """Return the HUD action under a mouse position."""

    for action, rect in BUTTONS.items():
        if rect.collidepoint(position):
            return action

    return None


def _draw_icon(
    surface: pygame.Surface,
    name: str,
    center: tuple[int, int],
    color: pygame.Color,
) -> None:
    """Draw simple icons using Pygame shapes."""

    x, y = center

    if name == "play":
        pygame.draw.polygon(
            surface,
            color,
            [(x - 4, y - 7), (x - 4, y + 7), (x + 7, y)],
        )

    elif name == "pause":
        pygame.draw.rect(surface, color, (x - 6, y - 7, 4, 14))
        pygame.draw.rect(surface, color, (x + 2, y - 7, 4, 14))

    elif name == "step":
        pygame.draw.polygon(
            surface,
            color,
            [(x - 7, y - 6), (x - 7, y + 6), (x + 2, y)],
        )
        pygame.draw.line(surface, color, (x + 7, y - 7), (x + 7, y + 7), 2)

    elif name == "reset":
        pygame.draw.arc(
            surface, color, (x - 7, y - 7, 14, 14), 0.55, 5.5, 2
        )
        pygame.draw.polygon(
            surface,
            color,
            [(x - 8, y - 7), (x - 1, y - 8), (x - 5, y - 1)],
        )

    elif name == "clear_cells":
        pygame.draw.rect(
            surface, color, (x - 7, y - 7, 14, 14), 1, border_radius=2
        )
        pygame.draw.line(surface, color, (x - 4, y - 4), (x + 4, y + 4), 2)
        pygame.draw.line(surface, color, (x + 4, y - 4), (x - 4, y + 4), 2)

    elif name == "clear_walls":
        pygame.draw.rect(surface, color, (x - 7, y - 6, 14, 12), 1)
        pygame.draw.line(surface, color, (x - 7, y), (x + 7, y), 1)
        pygame.draw.line(surface, color, (x, y - 6), (x, y + 6), 1)

    elif name == "minus":
        pygame.draw.line(surface, color, (x - 6, y), (x + 6, y), 2)

    elif name == "plus":
        pygame.draw.line(surface, color, (x - 6, y), (x + 6, y), 2)
        pygame.draw.line(surface, color, (x, y - 6), (x, y + 6), 2)


def _draw_button(
    surface: pygame.Surface,
    rect: pygame.Rect,
    label: str,
    icon: str,
    mouse_position: tuple[int, int],
    font: pygame.font.Font,
    accent: pygame.Color,
) -> None:
    """Draw one HUD button."""

    hovered = rect.collidepoint(mouse_position)

    fill = pygame.Color(
        COLORS["button_hover"] if hovered else COLORS["button"]
    )

    border = pygame.Color(
        COLORS["accent"] if hovered else COLORS["button_border"]
    )

    pygame.draw.rect(surface, fill, rect, border_radius=8)
    pygame.draw.rect(surface, border, rect, 1, border_radius=8)

    # Icon
    icon_center = (rect.x + 17, rect.centery)
    _draw_icon(surface, icon, icon_center, accent)

    # Label
    if label:
        label_surface = font.render(
            label, True, pygame.Color(COLORS["good"])
        )
        label_rect = label_surface.get_rect(
            midleft=(rect.x + 34, rect.centery)
        )
        surface.blit(label_surface, label_rect)


def draw_hud(
    surface: pygame.Surface,
    generation: int,
    population: int,
    speed: int,
    is_running: bool,
    mouse_position: tuple[int, int] = (-1, -1),
) -> None:
    """Draw the Earth-themed HUD and interactive controls."""

    title_font = pygame.font.SysFont("arial", 21, bold=True)
    label_font = pygame.font.SysFont("arial", 10, bold=True)
    value_font = pygame.font.SysFont("arial", 17, bold=True)
    status_font = pygame.font.SysFont("arial", 11, bold=True)
    button_font = pygame.font.SysFont("arial", 11, bold=True)
    speed_font = pygame.font.SysFont("arial", 15, bold=True)

    panel = pygame.Color(COLORS["target"])
    primary = pygame.Color(COLORS["good"])
    muted = pygame.Color(COLORS["muted"])
    accent = pygame.Color(COLORS["accent"])
    blue = pygame.Color(COLORS["blue"])

    # HUD background
    surface.fill(panel, (0, 0, BOARD_WIDTH, HUD_HEIGHT))

    # Bottom border
    pygame.draw.line(
        surface,
        pygame.Color(COLORS["button_border"]),
        (0, HUD_HEIGHT - 1),
        (BOARD_WIDTH, HUD_HEIGHT - 1),
        1,
    )

    # ------------------------------------------
    # TITLE AND STATUS
    # ------------------------------------------

    title = title_font.render("CELL ARCHITECT", True, primary)
    surface.blit(title, (18, 9))

    status = "SIMULATION RUNNING" if is_running else "SIMULATION PAUSED"

    status_color = (
        pygame.Color("#A8C686")
        if is_running
        else pygame.Color(COLORS["warning"])
    )

    pygame.draw.circle(surface, status_color, (24, 48), 4)

    status_surface = status_font.render(status, True, status_color)
    surface.blit(status_surface, (36, 42))

    # ------------------------------------------
    # STATISTICS
    # ------------------------------------------

    stats = [
        ("GENERATION", f"{generation:03}", 390),
        ("POPULATION", f"{population:03}", 525),
        ("SPEED", f"{speed} gen/s", 660),
    ]

    for label, value, x in stats:
        label_surface = label_font.render(label, True, muted)
        value_surface = value_font.render(value, True, primary)

        surface.blit(label_surface, (x, 10))
        surface.blit(value_surface, (x, 27))

    for x in (375, 510, 645):
        pygame.draw.line(
            surface,
            pygame.Color(COLORS["button_border"]),
            (x, 10),
            (x, 52),
            1,
        )

    # ------------------------------------------
    # ACTION BUTTONS
    # ------------------------------------------

    play_label = "PAUSE" if is_running else "PLAY"
    play_icon = "pause" if is_running else "play"

    _draw_button(
        surface, BUTTONS["play"], play_label, play_icon,
        mouse_position, button_font, accent
    )

    _draw_button(
        surface, BUTTONS["step"], "STEP", "step",
        mouse_position, button_font, blue
    )

    _draw_button(
        surface, BUTTONS["reset"], "RESET", "reset",
        mouse_position, button_font, accent
    )

    _draw_button(
        surface, BUTTONS["clear_cells"], "CLEAR CELLS", "clear_cells",
        mouse_position, button_font, pygame.Color(COLORS["pink"])
    )

    _draw_button(
        surface, BUTTONS["clear_walls"], "CLEAR WALLS", "clear_walls",
        mouse_position, button_font, pygame.Color(COLORS["wall"])
    )

    # ------------------------------------------
    # SPEED CONTROLS
    # ------------------------------------------

    _draw_button(
        surface, BUTTONS["speed_down"], "", "minus",
        mouse_position, button_font, blue
    )

    speed_surface = speed_font.render(str(speed), True, primary)
    speed_rect = speed_surface.get_rect(center=(660, 97))
    surface.blit(speed_surface, speed_rect)

    _draw_button(
        surface, BUTTONS["speed_up"], "", "plus",
        mouse_position, button_font, blue
    )
