# """World scrolling, bounds, and entity despawning helpers."""

# from dataclasses import dataclass
# import config


# @dataclass
# class World:
#     """Tracks camera position and the bounds of an unbounded game world."""

#     world_height: int = 2400
#     camera_y: float = 0.0
#     despawn_margin: float = 100.0
#     minimum_y: float = 0.0

#     def clamp_camera(self) -> float:
#         """Keep the camera inside the world and current viewport."""
#         # Stop scrolling when the camera reaches the bottom of the world.
#         maximum_camera = max(0.0, float(self.world_height - config.SCREEN_HEIGHT))
#         self.camera_y = max(
#             self.minimum_y,
#             min(float(self.camera_y), maximum_camera),
#         )
#         return self.camera_y

#     def update_camera(self, player_y: float, follow_y: float = 0.65) -> float:
#         """Scroll vertically while keeping the player below a viewport anchor."""
#         follow_line = config.SCREEN_HEIGHT * follow_y
#         self.camera_y = player_y - follow_line
#         return self.clamp_camera()

#     def world_to_screen_y(self, world_y: float) -> float:
#         """Convert a world position into a position shown on screen."""
#         return world_y - self.camera_y

#     def screen_to_world_y(self, screen_y: float) -> float:
#         """Convert a visible screen position back into world coordinates."""
#         return screen_y + self.camera_y

#     def entity_visible(self, x: float, y: float, width: float, height: float) -> bool:
#         """Return whether an entity intersects the visible viewport."""
#         screen_y = self.world_to_screen_y(y)
#         return (
#             x + width >= 0
#             and x <= config.SCREEN_WIDTH
#             and screen_y + height >= 0
#             and screen_y <= config.SCREEN_HEIGHT
#         )

#     def despawn_obstacles(self, lanes: list) -> int:
#         """Remove obstacles outside the horizontal viewport or hidden far above it."""
#         removed = 0

#         for lane in lanes:
#             if not hasattr(lane, "obstacles"):
#                 continue

#             kept = []
#             for obstacle in lane.obstacles:
#                 # Check both horizontal movement and vertical scrolling bounds.
#                 x = getattr(obstacle, "x", 0.0)
#                 y = getattr(obstacle, "y", getattr(lane, "y", 0.0))
#                 width = getattr(obstacle, "width", config.GRID_SIZE)
#                 height = getattr(obstacle, "height", config.GRID_SIZE)

#                 offscreen_horizontally = (
#                     x + width < -self.despawn_margin
#                     or x > config.SCREEN_WIDTH + self.despawn_margin
#                 )

#                 screen_y = self.world_to_screen_y(y)
#                 far_above_viewport = screen_y + height < -self.despawn_margin

#                 if offscreen_horizontally or far_above_viewport:
#                     removed += 1
#                 else:
#                     kept.append(obstacle)

#             lane.obstacles[:] = kept

#         return removed

#     def despawn_hidden_lanes(self, lanes: list) -> int:
#         """Remove lanes that are too far above the scrolling viewport."""
#         kept = []
#         removed = 0

#         for lane in lanes:
#             y = getattr(lane, "y", 0.0)
#             height = getattr(lane, "height", config.GRID_SIZE)
#             if self.world_to_screen_y(y) + height < -self.despawn_margin:
#                 removed += 1
#             else:
#                 kept.append(lane)

#         lanes[:] = kept
#         return removed
