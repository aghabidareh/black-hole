import pygame
import random
import math
from vector import Vector2D
from black_hole import BlackHole
from emitter import ParticleEmitter


class BlackHoleSimulation:
    def __init__(self, width=1200, height=800):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Black Dwarf - Relativistic Black Hole Simulation")
        self.clock = pygame.time.Clock()
        self.running = True

        self.black_hole = BlackHole(
            Vector2D(width // 2, height // 2),
            3000,
            20
        )

        self.emitter = ParticleEmitter(self.black_hole)
        self.mouse_pressed = False
        self.show_help = True
        self.emission_mode = "random"
        self.show_physics = True
        self.show_advanced_info = False
        self.simulation_speed = 1.0
        self.background_stars = self._generate_stars()
        self.show_grid = False
        self.show_orbits = True
        self.paused = False
        self.auto_emit = False
        self.auto_emit_timer = 0

    def _generate_stars(self):
        stars = []
        for _ in range(600):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)

            rand = random.random()
            if rand < 0.7:
                brightness = random.randint(30, 80)
                size = 1
            elif rand < 0.9:
                brightness = random.randint(80, 150)
                size = random.choice([1, 2])
            else:
                brightness = random.randint(150, 200)
                size = random.choice([2, 3])

            twinkle_phase = random.uniform(0, 2 * math.pi)
            twinkle_speed = random.uniform(0.3, 1.5)
            stars.append({
                'pos': (x, y),
                'brightness': brightness,
                'size': size,
                'twinkle_phase': twinkle_phase,
                'twinkle_speed': twinkle_speed
            })
        return stars

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.mouse_pressed = True
                elif event.button == 3:
                    mouse_pos = pygame.mouse.get_pos()
                    self.emitter.emit_radial_burst(mouse_pos, 80)
                elif event.button == 2:
                    mouse_pos = pygame.mouse.get_pos()
                    self.emitter.emit_spiral(mouse_pos, 50)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.mouse_pressed = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_c:
                    self.emitter.clear()
                elif event.key == pygame.K_SPACE:
                    mouse_pos = pygame.mouse.get_pos()
                    self.emitter.emit_radial_burst(mouse_pos, 100)
                elif event.key == pygame.K_h:
                    self.show_help = not self.show_help
                elif event.key == pygame.K_o:
                    modes = ["random", "orbital", "spiral", "directional"]
                    current_index = modes.index(self.emission_mode)
                    self.emission_mode = modes[(current_index + 1) % len(modes)]
                elif event.key == pygame.K_p:
                    self.show_physics = not self.show_physics
                elif event.key == pygame.K_i:
                    self.show_advanced_info = not self.show_advanced_info
                elif event.key == pygame.K_g:
                    self.show_grid = not self.show_grid
                elif event.key == pygame.K_l:
                    self.show_orbits = not self.show_orbits
                elif event.key == pygame.K_PAUSE or event.key == pygame.K_RETURN:
                    self.paused = not self.paused
                elif event.key == pygame.K_a:
                    self.auto_emit = not self.auto_emit
                elif event.key == pygame.K_UP:
                    self.simulation_speed = min(3.0, self.simulation_speed + 0.1)
                elif event.key == pygame.K_DOWN:
                    self.simulation_speed = max(0.1, self.simulation_speed - 0.1)
                elif event.key == pygame.K_r:
                    self.simulation_speed = 1.0
                elif event.key == pygame.K_e:
                    mouse_pos = pygame.mouse.get_pos()
                    for _ in range(5):
                        self.emitter.emit_high_energy(mouse_pos)
                elif event.key == pygame.K_1:
                    self.emission_mode = "random"
                elif event.key == pygame.K_2:
                    self.emission_mode = "orbital"
                elif event.key == pygame.K_3:
                    self.emission_mode = "spiral"
                elif event.key == pygame.K_4:
                    self.emission_mode = "directional"

    def update(self, dt):
        if self.paused:
            return

        effective_dt = dt * self.simulation_speed

        if self.auto_emit:
            self.auto_emit_timer += dt
            if self.auto_emit_timer > 0.1:
                self.auto_emit_timer = 0
                angle = random.uniform(0, 2 * math.pi)
                distance = random.uniform(150, 300)
                x = self.width // 2 + math.cos(angle) * distance
                y = self.height // 2 + math.sin(angle) * distance
                self.emitter.emit_orbital_particle((x, y))

        if self.mouse_pressed:
            mouse_pos = pygame.mouse.get_pos()
            if self.emission_mode == "orbital":
                self.emitter.emit_orbital_particle(mouse_pos)
            elif self.emission_mode == "spiral":
                if random.random() < 0.3:
                    self.emitter.emit_particle(mouse_pos)
            elif self.emission_mode == "directional":
                to_center = Vector2D(self.width // 2 - mouse_pos[0], self.height // 2 - mouse_pos[1])
                angle = math.atan2(to_center.y, to_center.x)
                self.emitter.emit_directional(mouse_pos, angle, spread=45)
            else:
                self.emitter.emit_particle(mouse_pos)

        self.black_hole.update_disk(effective_dt)
        self.emitter.update(effective_dt)

    def draw_grid(self):
        grid_color = (8, 10, 12)
        center = (self.width // 2, self.height // 2)

        for i in range(1, 8):
            radius = self.black_hole.schwarzschild_radius * i * 2
            pygame.draw.circle(self.screen, grid_color, center, int(radius), 1)

        for i in range(12):
            angle = (i / 12) * 2 * math.pi
            end_x = center[0] + math.cos(angle) * 400
            end_y = center[1] + math.sin(angle) * 400
            pygame.draw.line(self.screen, grid_color, center, (int(end_x), int(end_y)), 1)

    def draw_orbital_guides(self):
        center = (self.width // 2, self.height // 2)

        isco_color = (15, 30, 15)
        pygame.draw.circle(self.screen, isco_color, center, int(self.black_hole.isco), 1)

        photon_color = (30, 20, 30)
        pygame.draw.circle(self.screen, photon_color, center, int(self.black_hole.photon_sphere), 1)

    def draw(self):
        self.screen.fill((0, 0, 0))

        time = pygame.time.get_ticks() / 1000.0

        for star in self.background_stars:
            twinkle = math.sin(time * star['twinkle_speed'] + star['twinkle_phase'])
            brightness = int(star['brightness'] * (0.7 + 0.3 * twinkle))
            color = (brightness, brightness, brightness)
            pygame.draw.circle(self.screen, color, star['pos'], star['size'])

        if self.show_grid:
            self.draw_grid()

        if self.show_orbits:
            self.draw_orbital_guides()

        self.black_hole.draw(self.screen)
        self.emitter.draw(self.screen)

        if self.show_help:
            self.draw_help()

        self.draw_info()

        if self.show_physics:
            self.draw_physics_info()

        if self.show_advanced_info:
            self.draw_advanced_info()

        if self.paused:
            font = pygame.font.Font(None, 60)
            text = font.render("PAUSED", True, (255, 200, 100))
            text_rect = text.get_rect(center=(self.width // 2, self.height // 2))

            s = pygame.Surface((text_rect.width + 40, text_rect.height + 20))
            s.set_alpha(180)
            s.fill((0, 0, 0))
            self.screen.blit(s, (text_rect.x - 20, text_rect.y - 10))

            self.screen.blit(text, text_rect)

        pygame.display.flip()

    def draw_help(self):
        font = pygame.font.Font(None, 18)
        instructions = [
            "LEFT CLICK: Emit particles",
            "RIGHT CLICK: Burst emission (80)",
            "MIDDLE CLICK: Spiral emission",
            "SPACE: Large burst (100)",
            "O: Cycle emission modes",
            "1-4: Select mode directly",
            "E: High energy particles",
            "A: Toggle auto-emit",
            "P: Toggle physics info",
            "I: Toggle advanced info",
            "G: Toggle grid",
            "L: Toggle orbital guides",
            "PAUSE/ENTER: Pause sim",
            "C: Clear particles",
            "UP/DOWN: Speed +/-",
            "R: Reset speed",
            "H: Toggle help",
            "ESC: Exit"
        ]

        y_offset = 10
        for instruction in instructions:
            text = font.render(instruction, True, (180, 190, 200))
            bg_rect = text.get_rect(topleft=(8, y_offset - 2))
            bg_rect.inflate_ip(8, 4)

            s = pygame.Surface((bg_rect.width, bg_rect.height))
            s.set_alpha(140)
            s.fill((0, 0, 0))
            self.screen.blit(s, bg_rect)

            self.screen.blit(text, (10, y_offset))
            y_offset += 20

        mode_text = f"Mode: {self.emission_mode.upper()}"
        mode_surface = font.render(mode_text, True, (255, 220, 100))

        bg_rect = mode_surface.get_rect(topleft=(8, y_offset + 8))
        bg_rect.inflate_ip(8, 4)
        s = pygame.Surface((bg_rect.width, bg_rect.height))
        s.set_alpha(140)
        s.fill((0, 0, 0))
        self.screen.blit(s, bg_rect)

        self.screen.blit(mode_surface, (10, y_offset + 10))

    def draw_info(self):
        font = pygame.font.Font(None, 20)

        stable_orbits = sum(1 for p in self.emitter.particles if p.trapped_in_orbit)

        info_texts = [
            f"Particles: {len(self.emitter.particles)}",
            f"In Orbit: {stable_orbits}",
            f"FPS: {int(self.clock.get_fps())}",
            f"Speed: {self.simulation_speed:.1f}x"
        ]

        if self.auto_emit:
            info_texts.append("Auto-Emit: ON")

        y_offset = 10
        for text_str in info_texts:
            text = font.render(text_str, True, (190, 200, 210))
            bg_rect = text.get_rect(topleft=(self.width - 162, y_offset - 2))
            bg_rect.inflate_ip(8, 4)

            s = pygame.Surface((bg_rect.width, bg_rect.height))
            s.set_alpha(140)
            s.fill((0, 0, 0))
            self.screen.blit(s, bg_rect)

            self.screen.blit(text, (self.width - 160, y_offset))
            y_offset += 22

    def draw_physics_info(self):
        font_small = pygame.font.Font(None, 18)
        physics_y = self.height - 140

        physics_texts = [
            "Critical Radii:",
            f"Schwarzschild: {self.black_hole.schwarzschild_radius:.0f}",
            f"Event Horizon: {self.black_hole.event_horizon:.0f}",
            f"Ergosphere: {self.black_hole.ergosphere:.0f}",
            f"Photon Sphere: {self.black_hole.photon_sphere:.0f}",
            f"ISCO: {self.black_hole.isco:.0f}",
            f"Spin: {self.black_hole.spin:.2f}"
        ]

        max_width = max([font_small.size(t)[0] for t in physics_texts])
        bg_surface = pygame.Surface((max_width + 20, len(physics_texts) * 20 + 10))
        bg_surface.set_alpha(140)
        bg_surface.fill((0, 0, 0))
        self.screen.blit(bg_surface, (10, physics_y - 5))

        for i, text_str in enumerate(physics_texts):
            color = (220, 220, 100) if i == 0 else (160, 200, 255)
            text = font_small.render(text_str, True, color)
            self.screen.blit(text, (15, physics_y + i * 20))

    def draw_advanced_info(self):
        if len(self.emitter.particles) == 0:
            return

        font_small = pygame.font.Font(None, 18)
        info_y = self.height - 140

        avg_time_dilation = sum(p.time_dilation for p in self.emitter.particles) / len(self.emitter.particles)
        avg_redshift = sum(p.gravitational_redshift for p in self.emitter.particles) / len(self.emitter.particles)

        advanced_texts = [
            "Advanced Metrics:",
            f"Avg Time Dilation: {avg_time_dilation:.3f}",
            f"Avg Redshift: {avg_redshift:.3f}",
            f"Hawking Particles: {len(self.black_hole.hawking_particles)}",
            f"Grav Waves: {len(self.black_hole.gravitational_waves)}",
            f"Disk Particles: {len(self.black_hole.disk_particles)}"
        ]

        max_width = max([font_small.size(t)[0] for t in advanced_texts])
        bg_surface = pygame.Surface((max_width + 20, len(advanced_texts) * 20 + 10))
        bg_surface.set_alpha(140)
        bg_surface.fill((0, 0, 0))
        self.screen.blit(bg_surface, (self.width - max_width - 30, info_y - 5))

        for i, text_str in enumerate(advanced_texts):
            color = (220, 200, 100) if i == 0 else (200, 160, 255)
            text = font_small.render(text_str, True, color)
            self.screen.blit(text, (self.width - max_width - 25, info_y + i * 20))

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0

            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()