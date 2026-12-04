"""Common circular game-object behavior and collision helpers."""

import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH


class CircleShape(pygame.sprite.Sprite):
    """Base sprite with a center position, velocity, radius, and wrap movement."""

    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        raise NotImplementedError

    def update(self, dt: float) -> None:
        raise NotImplementedError

    def move_and_wrap(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.position.x %= SCREEN_WIDTH
        self.position.y %= SCREEN_HEIGHT

    def collides_with(self, other: "CircleShape") -> bool:
        return self.position.distance_to(other.position) <= self.radius + other.radius


def point_in_polygon(point: pygame.Vector2, polygon: list[pygame.Vector2]) -> bool:
    """Return whether a point is inside a polygon using ray casting."""
    inside = False
    previous = polygon[-1]
    for current in polygon:
        if (current.y > point.y) != (previous.y > point.y):
            crossing_x = (previous.x - current.x) * (point.y - current.y) / (
                previous.y - current.y
            ) + current.x
            if point.x < crossing_x:
                inside = not inside
        previous = current
    return inside


def point_to_segment_distance(
    point: pygame.Vector2, start: pygame.Vector2, end: pygame.Vector2
) -> float:
    segment = end - start
    if segment.length_squared() == 0:
        return point.distance_to(start)
    fraction = max(0.0, min(1.0, (point - start).dot(segment) / segment.length_squared()))
    closest = start + fraction * segment
    return point.distance_to(closest)


def circle_intersects_polygon(
    center: pygame.Vector2, radius: float, polygon: list[pygame.Vector2]
) -> bool:
    """Circle-versus-polygon test used for the ship's triangular hitbox."""
    if point_in_polygon(center, polygon):
        return True
    for index, vertex in enumerate(polygon):
        if center.distance_to(vertex) <= radius:
            return True
        next_vertex = polygon[(index + 1) % len(polygon)]
        if point_to_segment_distance(center, vertex, next_vertex) <= radius:
            return True
    return False
