
import pygame

from drawing_algorithms import dda_line


class DDALab:

    def __init__(self, screen):

        self.screen = screen

        self.cell_size = 25

        self.grid_x = 260
        self.grid_y = 145

        self.cols = 32
        self.rows = 19

        self.points = []
        self.pixels = []

        self.background = (25, 28, 38)
        self.grid_color = (65, 72, 85)
        self.pixel_color = (55, 160, 230)
        self.start_color = (50, 220, 120)
        self.end_color = (255, 180, 50)

        self.font = pygame.font.SysFont("Arial", 19)
        self.small_font = pygame.font.SysFont("Arial", 15)

    def draw_text(self, text, x, y, color=(240, 240, 240)):

        image = self.font.render(
            str(text), True, color
        )

        self.screen.blit(image, (x, y))

    def handle_click(self, mouse_pos):

        mx, my = mouse_pos

        gx = (mx - self.grid_x) // self.cell_size
        gy = (my - self.grid_y) // self.cell_size

        if not (0 <= gx < self.cols):
            return

        if not (0 <= gy < self.rows):
            return

        if len(self.points) >= 2:

            self.points = []
            self.pixels = []

        self.points.append((gx, gy))

        if len(self.points) == 2:

            x1, y1 = self.points[0]
            x2, y2 = self.points[1]

            self.pixels = dda_line(
                x1, y1, x2, y2
            )

    def draw_grid(self):

        width = self.cols * self.cell_size
        height = self.rows * self.cell_size

        # Draw grid lines
        for col in range(self.cols + 1):

            x = self.grid_x + col * self.cell_size

            pygame.draw.line(
                self.screen,
                self.grid_color,
                (x, self.grid_y),
                (x, self.grid_y + height)
            )

        for row in range(self.rows + 1):

            y = self.grid_y + row * self.cell_size

            pygame.draw.line(
                self.screen,
                self.grid_color,
                (self.grid_x, y),
                (self.grid_x + width, y)
            )

    def draw_pixels(self):

        for x, y in self.pixels:

            rect = (
                self.grid_x + x * self.cell_size + 2,
                self.grid_y + y * self.cell_size + 2,
                self.cell_size - 4,
                self.cell_size - 4
            )

            pygame.draw.rect(
                self.screen,
                self.pixel_color,
                rect
            )

        # Start point
        if len(self.points) >= 1:

            x, y = self.points[0]

            pygame.draw.rect(
                self.screen,
                self.start_color,
                (
                    self.grid_x + x * self.cell_size + 2,
                    self.grid_y + y * self.cell_size + 2,
                    self.cell_size - 4,
                    self.cell_size - 4
                )
            )

        # End point
        if len(self.points) == 2:

            x, y = self.points[1]

            pygame.draw.rect(
                self.screen,
                self.end_color,
                (
                    self.grid_x + x * self.cell_size + 2,
                    self.grid_y + y * self.cell_size + 2,
                    self.cell_size - 4,
                    self.cell_size - 4
                )
            )

    def draw_information(self):

        self.draw_text(
            "DDA LINE DRAWING LAB",
            260, 80, (55, 160, 230)
        )

        if len(self.points) == 0:

            message = "Click to select starting point"

        elif len(self.points) == 1:

            message = "Click to select ending point"

        else:

            message = f"Generated pixels: {len(self.pixels)}"

        self.draw_text(message, 260, 635)

        if len(self.points) == 2:

            x1, y1 = self.points[0]
            x2, y2 = self.points[1]

            self.draw_text(
                f"Start: ({x1}, {y1})",
                260, 670, self.start_color
            )

            self.draw_text(
                f"End: ({x2}, {y2})",
                500, 670, self.end_color
            )

    def draw(self):

        self.screen.fill(self.background)

        self.draw_information()
        self.draw_grid()
        self.draw_pixels()
