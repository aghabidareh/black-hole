import pygame
import math
import random
import numpy as np
from vector import Vector2D


class BlackHole:
    def __init__(self, position, mass, radius):
        self.position = position
        self.mass = mass
        self.radius = radius
        self.schwarzschild_radius = radius
        self.event_horizon = radius * 1.5
        self.photon_sphere = radius * 3.0
        self.isco = radius * 6.0
        self.ergosphere = radius * 2.0
        self.accretion_disk_inner = self.isco
        self.accretion_disk_outer = radius * 20
        self.rotation_angle = 0
        self.spin = 0.85
        self.gravitational_constant = 6000
        self.disk_particles = self._generate_disk_particles()
        self.hawking_particles = []
        self.gravitational_waves = []
        self.time = 0
        self.c = 1000
        self.photon_ring_cache = None
        self.shadow_cache = None

    def _generate_disk_particles(self):
        particles = []
        num_particles = 800
        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(self.accretion_disk_inner, self.accretion_disk_outer)
            radius_factor = (radius - self.accretion_disk_inner) / (self.accretion_disk_outer - self.accretion_disk_inner)

            x_offset = math.cos(angle) * radius
            y_offset = math.sin(angle) * radius * 0.25

            angular_velocity = math.sqrt(self.gravitational_constant * self.mass / (radius ** 3))
            speed = angular_velocity * 0.8

            r_isco_ratio = self.isco / radius
            temp = 50000 * (r_isco_ratio ** 0.75) * (1 - math.sqrt(r_isco_ratio))
            temp = max(2000, min(80000, temp))

            color = self._realistic_temperature_color(temp)

            size = max(1, int(6 * (1 - radius_factor) + random.uniform(0, 3)))

            particles.append({
                'angle': angle,
                'radius': radius,
                'speed': speed,
                'color': color,
                'size': size,
                'x_offset': x_offset,
                'y_offset': y_offset,
                'temp': temp,
                'phase': random.uniform(0, 2 * math.pi)
            })
        return particles

    def _realistic_temperature_color(self, temp):
        temp_k = temp / 1000.0

        if temp_k < 3:
            r = int(255 * min(1.0, temp_k / 2))
            g = int(80 * min(1.0, temp_k / 2))
            b = 0
        elif temp_k < 6:
            factor = (temp_k - 3) / 3
            r = 255
            g = int(80 + 100 * factor)
            b = int(20 * factor)
        elif temp_k < 15:
            factor = (temp_k - 6) / 9
            r = 255
            g = int(180 + 60 * factor)
            b = int(20 + 80 * factor)
        elif temp_k < 30:
            factor = (temp_k - 15) / 15
            r = int(255 - 30 * factor)
            g = int(240 - 20 * factor)
            b = int(100 + 100 * factor)
        else:
            r = 225
            g = 220
            b = 200

        return (min(255, max(0, r)), min(255, max(0, g)), min(255, max(0, b)))

    def gravitational_force(self, particle_pos):
        direction = self.position - particle_pos
        distance = direction.magnitude()

        if distance < 0.1:
            distance = 0.1

        r_s = self.schwarzschild_radius

        newtonian_force = (self.mass * self.gravitational_constant) / (distance ** 2)

        gr_correction = 1 + (3 * r_s) / (2 * distance)
        if distance < self.photon_sphere * 2:
            gr_correction *= (1 + r_s / distance)

        force_magnitude = newtonian_force * gr_correction

        if distance < self.event_horizon:
            force_magnitude *= (1 + math.exp(-(distance - r_s) / (r_s * 0.3))) * 2

        if distance < self.photon_sphere:
            photon_factor = 1 + 2 * (1 - distance / self.photon_sphere) ** 2
            force_magnitude *= photon_factor

        force_direction = direction.normalize()
        return force_direction * force_magnitude

    def frame_dragging_effect(self, particle_pos, particle_vel):
        to_particle = particle_pos - self.position
        distance = to_particle.magnitude()

        if distance < self.ergosphere * 1.5:
            tangent = Vector2D(-to_particle.y, to_particle.x).normalize()

            r_s = self.schwarzschild_radius
            drag_strength = (2 * self.spin * r_s * self.c) / (distance ** 2)
            drag_strength *= (1 - (distance / self.ergosphere)) if distance < self.ergosphere else 0.3

            drag_force = tangent * drag_strength
            return drag_force
        return Vector2D(0, 0)

    def get_orbital_velocity(self, particle_pos):
        to_particle = particle_pos - self.position
        distance = to_particle.magnitude()

        if distance < 1:
            return Vector2D(0, 0)

        tangent = Vector2D(-to_particle.y, to_particle.x).normalize()

        r_s = self.schwarzschild_radius
        v_squared = (self.gravitational_constant * self.mass) / distance
        v_squared *= (1 - 3 * r_s / (2 * distance))

        orbital_speed = math.sqrt(max(0, v_squared))

        if distance < self.isco:
            isco_factor = (distance / self.isco) ** 0.5
            orbital_speed *= isco_factor

        frame_drag_boost = (self.spin * r_s * 50) / distance if distance < self.ergosphere else 0
        orbital_speed += frame_drag_boost

        return tangent * orbital_speed

    def get_tidal_force(self, particle_pos):
        to_particle = particle_pos - self.position
        distance = to_particle.magnitude()

        if distance < 1:
            return 0

        r_s = self.schwarzschild_radius
        tidal = (2 * self.gravitational_constant * self.mass * r_s) / (distance ** 3)

        return min(tidal / 1000.0, 10.0)

    def doppler_shift(self, particle_pos, particle_vel):
        to_particle = particle_pos - self.position
        radial_vel = particle_vel.dot(to_particle.normalize())

        beta = radial_vel / self.c
        beta = max(-0.9, min(0.9, beta))

        shift_factor = math.sqrt((1 - beta) / (1 + beta))

        return shift_factor

    def update_disk(self, dt):
        self.time += dt
        self.rotation_angle += dt * 0.5

        for particle in self.disk_particles:
            particle['angle'] += particle['speed'] * dt

            turbulence = math.sin(particle['angle'] * 3 + particle['phase']) * 0.03
            effective_radius = particle['radius'] * (1 + turbulence)

            particle['x_offset'] = math.cos(particle['angle']) * effective_radius
            particle['y_offset'] = math.sin(particle['angle']) * effective_radius * 0.25

            if particle['radius'] > self.isco and random.random() < 0.0003:
                particle['radius'] -= dt * 1.5

        if random.random() < 0.08 * dt:
            if len(self.hawking_particles) < 40:
                angle = random.uniform(0, 2 * math.pi)
                distance = self.event_horizon + random.uniform(-2, 5)
                x = self.position.x + math.cos(angle) * distance
                y = self.position.y + math.sin(angle) * distance

                escape_angle = angle + random.uniform(-math.pi/6, math.pi/6)
                speed = random.uniform(60, 120)

                self.hawking_particles.append({
                    'pos': Vector2D(x, y),
                    'vel': Vector2D(math.cos(escape_angle) * speed, math.sin(escape_angle) * speed),
                    'life': 1.0,
                    'color': (random.randint(100, 180), random.randint(140, 220), 255),
                    'size': random.randint(1, 2)
                })

        for particle in self.hawking_particles[:]:
            particle['pos'] = particle['pos'] + particle['vel'] * dt
            particle['life'] -= dt * 0.5
            if particle['life'] <= 0:
                self.hawking_particles.remove(particle)

        if random.random() < 0.015 * dt:
            if len(self.gravitational_waves) < 6:
                self.gravitational_waves.append({
                    'radius': self.event_horizon,
                    'intensity': 1.0,
                    'speed': 250
                })

        for wave in self.gravitational_waves[:]:
            wave['radius'] += wave['speed'] * dt
            wave['intensity'] -= dt * 0.25
            if wave['intensity'] <= 0 or wave['radius'] > 450:
                self.gravitational_waves.remove(wave)

    def draw(self, screen):
        center = (int(self.position.x), int(self.position.y))

        for wave in self.gravitational_waves:
            intensity = int(80 * wave['intensity'])
            color = (intensity // 3, intensity // 4, intensity // 2)
            pygame.draw.circle(screen, color, center, int(wave['radius']), 1)

        sorted_particles = sorted(self.disk_particles, key=lambda p: p['y_offset'])

        for particle in sorted_particles:
            if particle['y_offset'] < 0:
                x = self.position.x + particle['x_offset']
                y = self.position.y + particle['y_offset']

                distance_from_center = math.sqrt(particle['x_offset']**2 + particle['y_offset']**2)
                normalized_dist = max(0.0, min(1.0, (distance_from_center - self.accretion_disk_inner) / (self.accretion_disk_outer - self.accretion_disk_inner)))

                brightness_factor = max(0.0, (1 - normalized_dist) ** 1.8)
                brightness_factor *= 0.4

                doppler_angle = particle['angle']
                doppler_factor = 1 + 0.6 * math.cos(doppler_angle - math.pi/2)
                brightness_factor *= doppler_factor
                brightness_factor = max(0.0, brightness_factor)

                color = tuple(min(255, max(0, int(c * brightness_factor))) for c in particle['color'])

                if brightness_factor > 0.05:
                    glow_size = int(particle['size'] * 2.5)
                    glow_color = tuple(min(255, max(0, int(c * 0.3))) for c in color)
                    pygame.draw.circle(screen, glow_color, (int(x), int(y)), glow_size)

                    pygame.draw.circle(screen, color, (int(x), int(y)), particle['size'])

        photon_ring_radius = self.photon_sphere * 0.95
        num_ring_particles = 200
        for i in range(num_ring_particles):
            angle = (i / num_ring_particles) * 2 * math.pi

            phase_offset = math.sin(angle * 3 + self.time * 0.5) * 0.08
            distortion = math.sin(angle * 5 + self.time) * 0.05
            effective_radius = photon_ring_radius * (1 + phase_offset + distortion)

            x = self.position.x + math.cos(angle) * effective_radius
            y = self.position.y + math.sin(angle) * effective_radius * 0.85

            brightness = 0.7 + 0.3 * math.sin(angle * 2 + self.time * 2)
            brightness *= (1 + 0.4 * math.cos(angle - math.pi/4))

            intensity = int(255 * brightness)
            color = (
                min(255, intensity),
                min(255, int(intensity * 0.6)),
                min(255, int(intensity * 0.2))
            )

            size = random.choice([2, 2, 2, 3, 3, 4])
            pygame.draw.circle(screen, color, (int(x), int(y)), size)

        for layer in range(20, 0, -1):
            shadow_radius = self.schwarzschild_radius + (self.photon_sphere - self.schwarzschild_radius) * (layer / 20)
            alpha = int(15 * (layer / 20))

            shadow_color = (alpha, alpha // 2, 0)
            pygame.draw.circle(screen, shadow_color, center, int(shadow_radius), max(1, layer // 4))

        bloom_layers = 35
        for i in range(bloom_layers, 0, -1):
            bloom_radius = self.photon_sphere + i * 12
            intensity = int(80 * (1 - i / bloom_layers) ** 2)

            glow_variation = math.sin(self.time + i * 0.1) * 0.3 + 0.7
            intensity = int(intensity * glow_variation)

            bloom_color = (
                min(255, int(intensity * 1.2)),
                min(255, int(intensity * 0.5)),
                min(255, int(intensity * 0.15))
            )
            pygame.draw.circle(screen, bloom_color, center, int(bloom_radius), 2)

        pygame.draw.circle(screen, (0, 0, 0), center, int(self.schwarzschild_radius))

        inner_shadow_steps = 15
        for i in range(inner_shadow_steps):
            radius = self.schwarzschild_radius * (1 - i / (inner_shadow_steps * 3))
            alpha = int(30 * (1 - i / inner_shadow_steps))
            shadow_color = (alpha // 3, alpha // 6, alpha // 8)
            if radius > 0:
                pygame.draw.circle(screen, shadow_color, center, int(radius))

        for particle in sorted_particles:
            if particle['y_offset'] >= 0:
                x = self.position.x + particle['x_offset']
                y = self.position.y + particle['y_offset']

                distance_from_center = math.sqrt(particle['x_offset']**2 + particle['y_offset']**2)
                normalized_dist = max(0.0, min(1.0, (distance_from_center - self.accretion_disk_inner) / (self.accretion_disk_outer - self.accretion_disk_inner)))

                brightness_factor = max(0.0, (1 - normalized_dist) ** 1.8)

                doppler_angle = particle['angle']
                doppler_factor = 1 + 0.6 * math.cos(doppler_angle - math.pi/2)
                brightness_factor *= doppler_factor
                brightness_factor = max(0.0, brightness_factor)

                color = tuple(min(255, max(0, int(c * brightness_factor))) for c in particle['color'])

                if brightness_factor > 0.05:
                    glow_size = int(particle['size'] * 2.5)
                    glow_color = tuple(min(255, max(0, int(c * 0.3))) for c in color)
                    pygame.draw.circle(screen, glow_color, (int(x), int(y)), glow_size)

                    pygame.draw.circle(screen, color, (int(x), int(y)), particle['size'])

        jet_visible = True
        if jet_visible:
            num_jet_segments = 80
            jet_points_top = []
            jet_points_bottom = []

            for i in range(num_jet_segments):
                t = i / num_jet_segments

                wobble = math.sin(self.time * 2 + t * 12) * 8
                wobble += math.cos(self.time * 1.5 + t * 8) * 5

                jet_length = self.accretion_disk_outer * 3

                y_top = self.position.y - self.schwarzschild_radius * 2 - t * jet_length
                y_bottom = self.position.y + self.schwarzschild_radius * 2 + t * jet_length

                jet_points_top.append((self.position.x + wobble, y_top))
                jet_points_bottom.append((self.position.x + wobble, y_bottom))

            for i in range(len(jet_points_top) - 1):
                t = i / len(jet_points_top)

                base_intensity = (1 - t) ** 2.5
                pulse = 0.7 + 0.3 * math.sin(self.time * 4 + t * 20)
                intensity = int(200 * base_intensity * pulse)

                jet_color = (
                    min(255, int(intensity * 0.9)),
                    min(255, int(intensity * 0.5)),
                    min(255, int(intensity * 0.2))
                )

                width = max(1, int(6 * (1 - t)))

                if intensity > 10:
                    pygame.draw.line(screen, jet_color,
                                   (int(jet_points_top[i][0]), int(jet_points_top[i][1])),
                                   (int(jet_points_top[i+1][0]), int(jet_points_top[i+1][1])), width)
                    pygame.draw.line(screen, jet_color,
                                   (int(jet_points_bottom[i][0]), int(jet_points_bottom[i][1])),
                                   (int(jet_points_bottom[i+1][0]), int(jet_points_bottom[i+1][1])), width)

        for particle in self.hawking_particles:
            intensity = particle['life']
            color = tuple(min(255, max(0, int(c * intensity * 0.6))) for c in particle['color'])
            size = max(1, int(particle['size'] * intensity))

            if size > 0 and sum(color) > 10:
                glow_size = size + 1
                glow_color = tuple(min(255, max(0, int(c * 0.4))) for c in color)
                pygame.draw.circle(screen, glow_color,
                                 (int(particle['pos'].x), int(particle['pos'].y)), glow_size)

                pygame.draw.circle(screen, color,
                                 (int(particle['pos'].x), int(particle['pos'].y)), size)
