import pygame

class Sprite:
    def __init__(self, sprite):
        self.sprite = sprite
        self.x = sprite[0]
        self.y = sprite[1]
        self.width = sprite[2]
        self.height = sprite[3]

def load_sprites(path):
    lines = open(f'assets/images/{path}.sprites').read().splitlines()
    sprites = [Sprite([int(string) for string in line.split(", ")]) for line in lines]

    return sprites

def get_sprite(sheet, sprite):
    sprite_return = pygame.Surface((sprite.width, sprite.height)).convert_alpha()
    sprite_return.fill((255, 0, 255))
    sprite_return.blit(sheet, (0, 0), sprite.sprite)

    return sprite_return

def get_sprites(sheet, sprites):
    sprites_return = [get_sprite(sheet, sprite) for sprite in sprites]

    return sprites_return
