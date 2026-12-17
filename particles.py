import pygame
from random import randint

def collide(self, rects):
    for rect in rects:
        if not rect:
            pass
        else:
            target_rect = pygame.Rect(self.x, self.y, 1, 1)
            if target_rect.colliderect(rect):
                return True

    return False

class Particle:
    def __init__(self, x, y, vel_x, vel_y, gravity, size, size_change):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.gravity = gravity
        self.size = size
        self.size_change = size_change
        self.collided = False

    def tick(self, rects, dt):
        self.x += self.vel_x * dt
        self.vel_y += self.gravity * dt
        self.y -= self.vel_y * dt
        if collide(self, rects):
            self.collided = True
        self.size += self.size_change * dt

    def render(self, surface, color, camera):
        pygame.draw.rect(surface, color, pygame.Rect(self.x - camera.x, self.y - camera.y, self.size, self.size))

class ParticleSystem:
    def __init__(self, x, y, vel_x, vel_y, gravity, size, size_change):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.gravity = gravity
        self.size = size
        self.size_change = size_change
        self.particles = []

    def append_particles(self, particles):
        for _ in range(particles):
            vel_x = randint(self.vel_x[0], self.vel_x[1]) / 100
            vel_y = randint(self.vel_y[0], self.vel_y[1]) / 100
            self.particles.append(Particle(self.x, self.y, vel_x, vel_y, self.gravity, self.size, self.size_change))

    def tick(self, rects, dt):
        for particle in self.particles:
            if particle.collided:
                self.particles.remove(particle)
            particle.tick(rects, dt)
            if particle.size <= 0:
                self.particles.pop(self.particles.index(particle))

    def render(self, surface, color, camera):
        for particle in self.particles:
            particle.render(surface, color, camera)
