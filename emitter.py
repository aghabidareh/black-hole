import random
import math
from vector import Vector2D
from particle import Particle


class ParticleEmitter:
    def __init__(self, black_hole):
        self.black_hole = black_hole
        self.particles = []

    def emit_particle(self, mouse_pos, initial_velocity=None):
        if initial_velocity is None:
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(120, 280)
            velocity = Vector2D(math.cos(angle) * speed, math.sin(angle) * speed)
        else:
            velocity = initial_velocity

        temp = random.uniform(3000, 30000)
        color = self._temperature_to_color(temp)

        particle = Particle(
            Vector2D(mouse_pos[0], mouse_pos[1]),
            velocity,
            color,
            random.randint(2, 5)
        )
        self.particles.append(particle)

    def emit_orbital_particle(self, mouse_pos):
        particle_pos = Vector2D(mouse_pos[0], mouse_pos[1])
        orbital_vel = self.black_hole.get_orbital_velocity(particle_pos)

        tangential_boost = random.uniform(0.85, 1.15)
        radial_component = random.uniform(-20, 20)

        velocity = orbital_vel * tangential_boost

        to_bh = self.black_hole.position - particle_pos
        radial_dir = to_bh.normalize()
        velocity = velocity + radial_dir * radial_component

        temp = random.uniform(8000, 40000)
        color = self._temperature_to_color(temp)

        particle = Particle(
            particle_pos,
            velocity,
            color,
            random.randint(3, 6)
        )
        self.particles.append(particle)

    def emit_radial_burst(self, position, count=30):
        for i in range(count):
            angle = (i / count) * 2 * math.pi + random.uniform(-0.1, 0.1)
            speed = random.uniform(180, 320)
            velocity = Vector2D(math.cos(angle) * speed, math.sin(angle) * speed)

            temp = random.uniform(5000, 35000)
            color = self._temperature_to_color(temp)

            particle = Particle(
                Vector2D(position[0], position[1]),
                velocity,
                color,
                random.randint(2, 5)
            )
            self.particles.append(particle)

    def emit_directional(self, position, direction_angle, spread=30):
        base_angle = direction_angle
        count = random.randint(5, 10)

        for i in range(count):
            angle_offset = random.uniform(-spread, spread) * (math.pi / 180)
            angle = base_angle + angle_offset
            speed = random.uniform(200, 350)

            velocity = Vector2D(math.cos(angle) * speed, math.sin(angle) * speed)

            temp = random.uniform(10000, 50000)
            color = self._temperature_to_color(temp)

            particle = Particle(
                Vector2D(position[0], position[1]),
                velocity,
                color,
                random.randint(3, 6)
            )
            self.particles.append(particle)

    def emit_spiral(self, position, count=40):
        for i in range(count):
            t = i / count
            angle = t * 4 * math.pi
            radius_offset = t * 50

            x = position[0] + math.cos(angle) * radius_offset
            y = position[1] + math.sin(angle) * radius_offset

            tangent_angle = angle + math.pi / 2
            speed = random.uniform(100, 200)
            velocity = Vector2D(math.cos(tangent_angle) * speed, math.sin(tangent_angle) * speed)

            temp = 5000 + t * 25000
            color = self._temperature_to_color(temp)

            particle = Particle(
                Vector2D(x, y),
                velocity,
                color,
                random.randint(2, 4)
            )
            self.particles.append(particle)

    def emit_high_energy(self, position):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(400, 600)
        velocity = Vector2D(math.cos(angle) * speed, math.sin(angle) * speed)

        color = (200, 220, 255)

        particle = Particle(
            Vector2D(position[0], position[1]),
            velocity,
            color,
            random.randint(4, 7)
        )
        self.particles.append(particle)

    def _temperature_to_color(self, temp):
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

    def update(self, dt):
        for particle in self.particles[:]:
            particle.update(self.black_hole, dt)
            if not particle.alive:
                self.particles.remove(particle)

    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)

    def clear(self):
        self.particles.clear()