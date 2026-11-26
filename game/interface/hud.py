
"""Cosmic HUD and clickable controls for Cell Architect."""

import pygame

from game.config import COLORS, BOARD_WIDTH, HUD_HEIGHT


# Button positions are shared by drawing and click detection.
BUTTONS = {
    "play": pygame.Rect(16, 67, 104, 43),
    "step": pygame.Rect(128, 67, 84, 43),
    "reset": pygame.Rect(220, 67, 88, 43),
    "clear_cells": pygame.Rect(316, 67, 112, 43),
    "clear_walls": pygame.Rect(436, 67, 112, 43),
    "speed_down": pygame.Rect(556, 70, 38, 37),
    "speed_up": pygame.Rect(679, 70, 38, 37),
}


def hud_action_at(position: tuple[int, int]) -> str | None:
    """Return the HUD action under a mouse position, if any."""

    for action, rect in BUTTONS.items():
        if rect.collidepoint(position):
            return action

    return None


def _draw_icon(
    surface: pygame.Surface,
    name: str,
    center: tuple[int, int],
    color: tuple[int, int, int],
) -> None:
    """Draw a small icon using native Pygame shapes."""

    x, y = center

    if name == "play":
        pygame.draw.polygon(
            surface,
            color,
            [(x - 4, y - 7), (x - 4, y + 7), (x + 7, y)],
        )

    elif name == "pause":
        pygame.draw.rect(surface, color, (x - 6, y - 7, 4, 14), border_radius=1)
        pygame.draw.rect(surface, color, (x + 2, y - 7, 4, 14), border_radius=1)

    elif name == "step":
        pygame.draw.polygon(
            surface,
            color,
            [(x - 7, y - 6), (x - 7, y + 6), (x + 2, y)],
        )
        pygame.draw.line(surface, color, (x + 7, y - 7), (x + 7, y + 7), 2)

    elif name == "reset":
        pygame.draw.arc(
            surface,
            color,
            (x - 7, y - 7, 14, 14),
            0.55,
            5.5,
            2,
        )
        pygame.draw.polygon(
            surface,
            color,
            [(x - 8, y - 7), (x - 1, y - 8), (x - 5, y - 1)],
        )

    elif name == "clear_cells":
        pygame.draw.rect(
            surface, color, (x - 7, y - 7, 13, 13), 1, border_radius=2
        )
        pygame.draw.line(surface, color, (x - 4, y - 4), (x + 3, y + 3), 2)
        pygame.draw.line(surface, color, (x + 3, y - 4), (x - 4, y + 3), 2)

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
    accent: tuple[int, int, int],
) -> None:
    """Draw one interactive-looking HUD button."""

    hovered = rect.collidepoint(mouse_position)

    fill = (
        pygame.Color(COLORS["button_hover"])
        if hovered
        else pygame.Color(COLORS["button"])
    )

    border = (
        pygame.Color(COLORS["pink"])
        if hovered
        else pygame.Color(COLORS["button_border"])
    )

    pygame.draw.rect(surface, fill, rect, border_radius=9)
    pygame.draw.rect(surface, border, rect, width=1, border_radius=9)

    icon_center = (rect.x + 17, rect.centery)
    _draw_icon(surface, icon, icon_center, accent)

    text_surface = font.render(label, True, pygame.Color(COLORS["good"]))
    text_rect = text_surface.get_rect(
        midleft=(rect.x + 34, rect.centery)
    )
    surface.blit(text_surface, text_rect)


def draw_hud(
    surface: pygame.Surface,
    generation: int,
    population: int,
    speed: int,
    is_running: bool,
    mouse_position: tuple[int, int] = (-1, -1),
) -> None:
    """Draw the cosmic information panel and clickable controls."""

    title_font = pygame.font.SysFont("arial", 21, bold=True)
    label_font = pygame.font.SysFont("arial", 10, bold=True)
    value_font = pygame.font.SysFont("arial", 17, bold=True)
    status_font = pygame.font.SysFont("arial", 12, bold=True)
    button_font = pygame.font.SysFont("arial", 12, bold=True)
    speed_font = pygame.font.SysFont("arial", 15, bold=True)

    panel = pygame.Color(COLORS["target"])
    primary = pygame.Color(COLORS["good"])
    muted = pygame.Color(COLORS["muted"])
    accent = pygame.Color(COLORS["accent"])
    blue = pygame.Color(COLORS["blue"])

    # Main panel and subtle bottom border
    surface.fill(panel, (0, 0, BOARD_WIDTH, HUD_HEIGHT))
    pygame.draw.line(
        surface,
        pygame.Color(COLORS["button_border"]),
        (0, HUD_HEIGHT - 1),
        (BOARD_WIDTH, HUD_HEIGHT - 1),
        1,
    )

    # Game title
    title = title_font.render("CELL ARCHITECT", True, primary)
    surface.blit(title, (17, 8))

    # Running / paused indicator
    status = "SIMULATION RUNNING" if is_running else "SIMULATION PAUSED"
    status_color = (
        pygame.Color("#63E6BE")
        if is_running
        else pygame.Color(COLORS["warning"])
    )

    pygame.draw.circle(surface, status_color, (24, 46), 4)

    status_surface = status_font.render(status, True, status_color)
    surface.blit(status_surface, (35, 38))

    # Statistics across the top row
    stats = [
        ("GENERATION", f"{generation:03}", 390),
        ("POPULATION", f"{population:03}", 525),
        ("SPEED", f"{speed} gen/s", 660),
    ]

    for label, value, x in stats:
        label_surface = label_font.render(label, True, muted)
        value_surface = value_font.render(value, True, primary)

        surface.blit(label_surface, (x, 9))
        surface.blit(value_surface, (x, 25))

    # Small separators between statistics
    for x in (375, 510, 645):
        pygame.draw.line(
            surface,
            pygame.Color(COLORS["button_border"]),
            (x, 10),
            (x, 49),
            1,
        )

    # Main action buttons
    play_label = "PAUSE" if is_running else "PLAY"
    play_icon = "pause" if is_running else "play"

    _draw_button(
        surface, BUTTONS["play"], play_label, play_icon,
        mouse_position, button_font, pygame.Color("#63E6BE")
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

    # Speed decrement button
    _draw_button(
        surface, BUTTONS["speed_down"], "", "minus",
        mouse_position, button_font, blue
    )

    # Speed value between the two speed buttons
    speed_surface = speed_font.render(str(speed), True, primary)
    speed_rect = speed_surface.get_rect(center=(636, 88))
    surface.blit(speed_surface, speed_rect)

    # Speed increment button
    _draw_button(
        surface, BUTTONS["speed_up"], "", "plus",
        mouse_position, button_font, blue
    )
