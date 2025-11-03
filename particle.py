import pygame
import math
import random
from vector import Vector2D


class Particle:
    def __init__(self, position, velocity, color, size):
        self.position = position
        self.velocity = velocity
        self.initial_velocity = velocity
        self.color = color
        self.original_color = color
        self.size = size
        self.alive = True
        self.trail = []
        self.max_trail_length = 100
        self.mass = 1
        self.time_dilation = 1.0
        self.gravitational_redshift = 1.0
        self.spaghettification = 0
        self.angular_momentum = 0
        self.energy = 1.0
        self.trapped_in_orbit = False
        self.orbit_stable_counter = 0
        self.proper_time = 0
        self.age = 0
        self.doppler_shift = 1.0
        self.tidal_stretch = 0

    def calculate_physics_effects(self, black_hole):
        distance_to_bh = (self.position - black_hole.position).magnitude()

        if distance_to_bh < 0.1:
            distance_to_bh = 0.1

        rs = black_hole.schwarzschild_radius

        if distance_to_bh < black_hole.photon_sphere * 2:
            ratio = rs / distance_to_bh
            self.time_dilation = math.sqrt(max(0.01, 1 - ratio))
        else:
            self.time_dilation = 1.0

        if distance_to_bh < black_hole.event_horizon * 3:
            gravitational_potential = -rs / distance_to_bh
            self.gravitational_redshift = math.sqrt(max(0.05, 1 + 2 * gravitational_potential / (black_hole.c ** 2)))
        else:
            self.gravitational_redshift = 1.0

        self.tidal_stretch = black_hole.get_tidal_force(self.position)
        self.spaghettification = min(1.0, self.tidal_stretch / 5.0)

        to_bh = black_hole.position - self.position
        perpendicular = Vector2D(-to_bh.y, to_bh.x)
        self.angular_momentum = self.velocity.dot(perpendicular.normalize()) * distance_to_bh

        speed = self.velocity.magnitude()
        kinetic_energy = 0.5 * speed * speed
        potential_energy = -(black_hole.mass * black_hole.gravitational_constant) / max(1, distance_to_bh)
        self.energy = kinetic_energy + potential_energy

        self.doppler_shift = black_hole.doppler_shift(self.position, self.velocity)

    def check_orbital_stability(self, black_hole):
        distance = (self.position - black_hole.position).magnitude()

        if black_hole.isco < distance < black_hole.accretion_disk_outer * 0.8:
            orbital_vel = black_hole.get_orbital_velocity(self.position)
            velocity_difference = (self.velocity - orbital_vel).magnitude()

            if velocity_difference < 40:
                self.orbit_stable_counter += 1
                if self.orbit_stable_counter > 40:
                    self.trapped_in_orbit = True
            else:
                self.orbit_stable_counter = max(0, self.orbit_stable_counter - 2)
                if self.orbit_stable_counter == 0:
                    self.trapped_in_orbit = False
        else:
            self.orbit_stable_counter = max(0, self.orbit_stable_counter - 1)
            if self.orbit_stable_counter == 0:
                self.trapped_in_orbit = False

    def update(self, black_hole, dt):
        self.age += dt
        self.calculate_physics_effects(black_hole)
        self.check_orbital_stability(black_hole)

        distance_to_bh = (self.position - black_hole.position).magnitude()

        effective_dt = dt * self.time_dilation
        self.proper_time += effective_dt

        gravitational_force = black_hole.gravitational_force(self.position)

        frame_drag = black_hole.frame_dragging_effect(self.position, self.velocity)
        total_force = gravitational_force + frame_drag

        if distance_to_bh < black_hole.isco * 1.5 and distance_to_bh > black_hole.event_horizon:
            orbital_velocity = black_hole.get_orbital_velocity(self.position)

            to_orbital = orbital_velocity - self.velocity
            alignment = to_orbital.magnitude()

            if alignment > 0:
                orbital_correction = to_orbital * (0.015 * effective_dt)
                self.velocity = self.velocity + orbital_correction

        acceleration = total_force * effective_dt

        if distance_to_bh < black_hole.photon_sphere:
            geodesic_factor = 1 + (black_hole.schwarzschild_radius / distance_to_bh) ** 2
            acceleration = acceleration * geodesic_factor

        self.velocity = self.velocity + acceleration

        speed = self.velocity.magnitude()
        c = black_hole.c

        if speed > c * 0.5:
            beta = speed / c
            gamma = 1.0 / math.sqrt(max(0.01, 1.0 - beta ** 2))
            relativistic_factor = min(gamma, 5.0)
            self.velocity = self.velocity / (1 + (relativistic_factor - 1) * 0.5)

        if distance_to_bh < black_hole.photon_sphere:
            chaos_strength = (1 - distance_to_bh / black_hole.photon_sphere) ** 2
            perturbation = Vector2D(
                random.uniform(-1, 1),
                random.uniform(-1, 1)
            )
            perturbation = perturbation.normalize() * chaos_strength * 30
            self.velocity = self.velocity + perturbation * effective_dt

        self.position = self.position + self.velocity * effective_dt

        trail_interval = max(1, int(2.5 / max(0.1, self.time_dilation)))
        should_add_trail = (len(self.trail) == 0 or
                           (len(self.trail) > 0 and
                            (self.position - Vector2D(self.trail[-1][0], self.trail[-1][1])).magnitude() > trail_interval))

        if should_add_trail:
            trail_alpha = min(1.0, self.time_dilation * 1.5)
            self.trail.append((int(self.position.x), int(self.position.y), trail_alpha))

        if len(self.trail) > self.max_trail_length:
            self.trail.pop(0)

        if distance_to_bh < black_hole.schwarzschild_radius:
            self.alive = False

        bounds_margin = 600
        if (self.position.x < -bounds_margin or self.position.x > 1200 + bounds_margin or
            self.position.y < -bounds_margin or self.position.y > 800 + bounds_margin):
            self.alive = False

        if self.age > 120:
            self.alive = False

    def draw(self, screen):
        if len(self.trail) > 2:
            for i in range(len(self.trail) - 1):
                alpha = (i / len(self.trail))
                trail_alpha = self.trail[i][2] if len(self.trail[i]) > 2 else 1.0

                base_color = self.color
                redshift_mod = self.gravitational_redshift * self.doppler_shift

                trail_color = (
                    int(base_color[0] * alpha * redshift_mod * trail_alpha),
                    int(base_color[1] * alpha * redshift_mod * trail_alpha * 0.8),
                    int(base_color[2] * alpha * redshift_mod * trail_alpha * 0.6)
                )

                thickness = max(1, int(4 * alpha * (0.5 + 0.5 * self.time_dilation)))

                try:
                    pygame.draw.line(screen, trail_color,
                                   (self.trail[i][0], self.trail[i][1]),
                                   (self.trail[i + 1][0], self.trail[i + 1][1]),
                                   thickness)
                except:
                    pass

        redshift_factor = self.gravitational_redshift * self.doppler_shift

        if redshift_factor < 0.8:
            r = min(255, int(self.color[0] * redshift_factor * 1.3))
            g = int(self.color[1] * redshift_factor * 0.6)
            b = int(self.color[2] * redshift_factor * 0.3)
        elif redshift_factor > 1.2:
            r = int(self.color[0] * redshift_factor * 0.7)
            g = int(self.color[1] * redshift_factor * 0.8)
            b = min(255, int(self.color[2] * redshift_factor * 1.4))
        else:
            r = int(self.color[0] * redshift_factor)
            g = int(self.color[1] * redshift_factor)
            b = int(self.color[2] * redshift_factor)

        particle_color = (
            min(255, max(0, r)),
            min(255, max(0, g)),
            min(255, max(0, b))
        )

        draw_size = max(1, int(self.size * (1 + self.spaghettification * 1.5)))

        if self.time_dilation < 0.5:
            glow_size = draw_size + int(6 * (1 - self.time_dilation))
            glow_intensity = int(150 * (1 - self.time_dilation))
            glow_color = (glow_intensity, glow_intensity // 4, 0)
            pygame.draw.circle(screen, glow_color,
                             (int(self.position.x), int(self.position.y)),
                             glow_size, 1)

        if self.trapped_in_orbit:
            glow_size = draw_size + 4
            orbit_glow = int(80 + 60 * math.sin(self.proper_time * 2))
            pygame.draw.circle(screen, (40, orbit_glow, 120),
                             (int(self.position.x), int(self.position.y)),
                             glow_size, 1)

        glow_size = draw_size + 2
        glow_color = tuple(int(c * 0.6) for c in particle_color)
        pygame.draw.circle(screen, glow_color,
                         (int(self.position.x), int(self.position.y)),
                         glow_size)

        pygame.draw.circle(screen, particle_color,
                         (int(self.position.x), int(self.position.y)),
                         draw_size)

        if self.spaghettification > 0.2:
            stretch_length = int(15 * self.spaghettification)

            to_bh = (self.position - Vector2D(600, 400)).normalize()
            end_point = self.position + to_bh * stretch_length

            stretch_color = (
                min(255, particle_color[0] + 60),
                particle_color[1] // 2,
                particle_color[2] // 3
            )

            width = max(1, int(3 * self.spaghettification))
            pygame.draw.line(screen, stretch_color,
                           (int(self.position.x), int(self.position.y)),
                           (int(end_point.x), int(end_point.y)), width)

        if self.doppler_shift < 0.7:
            indicator_size = 2
            indicator_color = (180, 60, 40)
            offset_y = draw_size + 6
            pygame.draw.circle(screen, indicator_color,
                             (int(self.position.x), int(self.position.y - offset_y)),
                             indicator_size)
        elif self.doppler_shift > 1.3:
            indicator_size = 2
            indicator_color = (60, 100, 180)
            offset_y = draw_size + 6
            pygame.draw.circle(screen, indicator_color,
                             (int(self.position.x), int(self.position.y - offset_y)),
                             indicator_size)