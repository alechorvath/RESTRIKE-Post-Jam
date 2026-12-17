import pygame
from pygame.locals import *
import text
import spritesheet
import time
import particles
import sys
import math
from random import randint

# ========== OPTIONS ==========
fullscreen = False
framerate = 60
show_fps = False
crosshair_disabled = False
zone_disabled = True
editor_enabled = False
music_muted = False
golden = False

options = open('options.txt').readlines()
for line in options:
    option = line.split(": ")
    if option[0] == "fullscreen":
        fullscreen = bool(int(option[1]))
    elif option[0] == "framerate":
        framerate = int(option[1])
    elif option[0] == "show fps":
        show_fps = bool(int(option[1]))
    elif option[0] == "disable crosshair":
        crosshair_disabled = bool(int(option[1]))
    elif option[0] == "disable zone":
        zone_disabled = bool(int(option[1]))
    elif option[0] == "enable editor":
        editor_enabled = bool(int(option[1]))
    elif option[0] == "mute music":
        music_muted = bool(int(option[1]))
    elif option[0] == "golden":
        golden = bool(int(option[1]))

# ========== SETUP ==========
pygame.init()
pygame.mixer.pre_init(44100, 16, 2, 4096)
pygame.mixer.set_num_channels(32)
pygame.mixer.init()

if fullscreen:
    window = pygame.display.set_mode((1920, 1080), DOUBLEBUF | FULLSCREEN, 16)
else:
    window = pygame.display.set_mode((960, 540), DOUBLEBUF, 16)
pygame.display.set_icon(pygame.image.load('assets/images/icon.png'))
pygame.display.set_caption("RE: STRIKE")
display = pygame.Surface((384, 216))

if not crosshair_disabled:
    pygame.mouse.set_visible(False)

# ========== IMAGES ==========
def load_image(path):
    image = pygame.image.load(f'assets/images/{path}.png').convert_alpha()

    return image

# ----- UI -----
crosshair_image = load_image('ui/crosshair')
health_bar_image = load_image('ui/health_bar')
health_bar_fill_image = load_image('ui/health_bar_fill')
health_heads_sheet = load_image('ui/health_heads')
health_heads_sprites = spritesheet.load_sprites('ui/health_heads')
health_heads_images = spritesheet.get_sprites(health_heads_sheet, health_heads_sprites)

# ----- LEVEL -----
tileset_sheet = load_image('level/tileset')
tileset_sprites = spritesheet.load_sprites('level/tileset')
tileset_images = spritesheet.get_sprites(tileset_sheet, tileset_sprites)
guard_body_01_image = load_image('level/guard_body_01')
guard_body_02_image = load_image('level/guard_body_02')
guard_gun_01_image = load_image('level/guard_gun_01')
alarm_screen_image = load_image('level/alarm_screen')

# ----- PLAYER -----
if golden:
    player_idle_sheet = load_image('unused/player/OPEN_ME/idle_gold')
    player_idle_helmet_sheet = load_image('player/idle_helmet_red')
    player_idle_jacket_sheet = load_image('player/idle_jacket_green')
    player_idle_jumpsuit_sheet = load_image('player/idle_jumpsuit_orange')
    player_run_sheet = load_image('unused/player/OPEN_ME/run_gold')
    player_jump_sheet = load_image('unused/player/OPEN_ME/jump_gold')
    player_wall_slide_image = [load_image('unused/player/OPEN_ME/wall_slide_gold')]
    player_attack_sheet = load_image('unused/player/OPEN_ME/attack_gold')
else:
    player_idle_sheet = load_image('player/idle')
    player_idle_helmet_sheet = load_image('player/idle_helmet_red')
    player_idle_jacket_sheet = load_image('player/idle_jacket_green')
    player_idle_jumpsuit_sheet = load_image('player/idle_jumpsuit_orange')
    player_run_sheet = load_image('player/run')
    player_jump_sheet = load_image('player/jump')
    player_wall_slide_image = [load_image('player/wall_slide')]
    player_attack_sheet = load_image('player/attack')
player_idle_sprites = spritesheet.load_sprites('player/idle')
player_idle_images = spritesheet.get_sprites(player_idle_sheet, player_idle_sprites)
player_idle_helmet_images = spritesheet.get_sprites(player_idle_helmet_sheet, player_idle_sprites)
player_idle_jacket_images = spritesheet.get_sprites(player_idle_jacket_sheet, player_idle_sprites)
player_idle_jumpsuit_images = spritesheet.get_sprites(player_idle_jumpsuit_sheet, player_idle_sprites)
player_run_sprites = spritesheet.load_sprites('player/run')
player_run_images = spritesheet.get_sprites(player_run_sheet, player_run_sprites)
player_jump_sprites = spritesheet.load_sprites('player/jump')
player_jump_images = spritesheet.get_sprites(player_jump_sheet, player_jump_sprites)
player_jump_sprites = spritesheet.load_sprites('player/jump')
player_jump_images = spritesheet.get_sprites(player_jump_sheet, player_jump_sprites)
player_jump_sprites = spritesheet.load_sprites('player/jump')
player_jump_images = spritesheet.get_sprites(player_jump_sheet, player_jump_sprites)
player_attack_sprites = spritesheet.load_sprites('player/attack')
player_attack_images = spritesheet.get_sprites(player_attack_sheet, player_attack_sprites)

# ----- MONSTER -----
monster_image = load_image('enemies/monster/monster')
bullet_sheet = load_image('enemies/monster/energy_orb')
bullet_sprites = spritesheet.load_sprites('enemies/monster/energy_orb')
bullet_images = spritesheet.get_sprites(bullet_sheet, bullet_sprites)

# ========== MUSIC ==========
def load_music(path, volume=1.0):
    music = pygame.mixer.Sound(f'assets/audio/music/{path}.mp3')
    music.set_volume(volume)

    return music

combat_music = load_music('combat', 0.33)

# ========== SOUNDS ==========
def load_sound(path, volume=1.0):
    sound = pygame.mixer.Sound(f'assets/audio/sounds/{path}.mp3')
    sound.set_volume(volume)

    return sound

# ----- PLAYER -----
walk_01_sound = load_sound('player/walk_01', 0.075)
walk_02_sound = load_sound('player/walk_02', 0.075)
jump_sound = load_sound('player/jump', 0.5)
land_01_sound = load_sound('player/land_01', 0.33)
land_02_sound = load_sound('player/land_02', 0.33)
wall_grab_sound = load_sound('player/wall_grab', 0.125)
wall_slide_sound = load_sound('player/wall_slide', 0.033)
sword_01_sound = load_sound('player/sword_01', 0.33)
sword_02_sound = load_sound('player/sword_02', 0.33)
hurt_01_sound = load_sound('player/hurt_01', 0.1)
hurt_02_sound = load_sound('player/hurt_02', 0.1)

# ----- MONSTER -----
fire_01_sound = load_sound('enemies/monster/fire_01', 0.01)
fire_02_sound = load_sound('enemies/monster/fire_02', 0.025)
monster_hurt_01_sound = load_sound('enemies/monster/hurt_01', 0.125)
monster_hurt_02_sound = load_sound('enemies/monster/hurt_02', 0.125)
growl_01_sound = load_sound('enemies/monster/growl_01', 0.125)
growl_02_sound = load_sound('enemies/monster/growl_02', 0.125)
monster_death_01_sound = load_sound('enemies/monster/death_01', 0.125)
monster_death_02_sound = load_sound('enemies/monster/death_02', 0.125)

# ========== VARIABLES ==========
mouse = pygame.Vector2()
mouse_pressed = False

editor = False
e_pressed = False
cur_brush = 0
minus_pressed = False
equals_pressed = False
brush_mode = ""

player_animation = "idle"
player_images = player_idle_images
player_frame_duration = 0.016 * 8
player_frame = 0
player_animation_frame = 0
max_frame = 6

player_flipped = False
player_speed = 0
true_velocity = 0
health = 100
hit = False
grounded = True
landed = True
wall_sliding = False
wall_slide_dir = ""
wall_slide_sound_playing = False
attacking = False
attacked = False
hurt_time = -1

line_start = pygame.Vector2()
line_end = pygame.Vector2()
line_length = 0
player_angle = 0
launch = pygame.Vector2()

bullets = []

slow_motion = 1
slow_motion_multiplier = 1 / slow_motion
slow_motion_bars_size = 0
slow_motion_bars = [pygame.Rect(0, 0, 384, slow_motion_bars_size), pygame.Rect(0, 216 - slow_motion_bars_size, 384, slow_motion_bars_size)]

kills = 0
score = 0

zone_size = 0
zone_time = -1

start_time = time.time()
last_time = time.time()
dt = 1

# ========== PARTICLES ==========
wall_slide_left_particles = particles.ParticleSystem(0, 0, (0, 25), (-25, 0), -0.33, 3, -0.075)
wall_slide_right_particles = particles.ParticleSystem(0, 0, (-25, 0), (-25, 0), -0.33, 3, -0.075)
blood_particles = particles.ParticleSystem(0, 0, (-75, 75), (-50, 333), -0.25, 4, -0.05)
player_blood_particles = particles.ParticleSystem(0, 0, (-33, 3), (-25, 250), -0.25, 3, -0.05)

class Enemy:
    def __init__(self, enemy, position):
        self.enemy = enemy
        self.x = position[0]
        self.y = position[1]
        if enemy == 0:
            self.width = 16
            self.height = 40
        elif enemy == 1:
            self.width = 39
            self.height = 29
        self.alive = True
        self.death_time = 0
        self.respawn_time = 0
        self.health = 100
        self.angle = 0
        self.flipped = False
        self.animation = "fire"
        self.frame = 0
        self.animation_frame = 0
        self.frame_duration = 0
        self.fire_time = time.time()
        self.hurt_time = -1

    def set_animation(self, animation):
        self.animation = animation
        self.frame = 0
        self.animation_frame = 0
        if animation == "run":
            self.frame_duration = 8

    def animate(self):
        pass

    def render(self, surface):
        # x = (self.x - camera.x) + (self.width / 2)
        # y = self.y - camera.y - 8
        # text.render_centered(display, f"{self.health}", 'assets/font.ttf', 16, (255, 0, 0), (x, y))
        if player.x - self.x < 0:
            self.flipped = True
        else:
            self.flipped = False
        if self.enemy == 1:
            enemy_image = pygame.transform.flip(monster_image, self.flipped, False)
        surface.blit(enemy_image, (self.x - camera.x - 29, self.y - camera.y - 55))

    def render_rect(self, surface):
        pygame.draw.rect(surface, (255, 0, 0), pygame.Rect(self.x - camera.x, self.y - camera.y, self.width, self.height), 1)

class Bullet:
    def __init__(self, position, angle):
        self.x = position[0]
        self.y = position[1]
        self.angle = angle

    def tick(self):
        self.x += math.sin(self.angle) * (4 * dt)
        self.y += math.cos(self.angle) * (4 * dt)
        if self.x < 0:
            bullets.remove(self)
        if self.x > 16 * level_columns:
            bullets.remove(self)
        if self.y < 0:
            bullets.remove(self)
        if self.y > 16 * level_rows:
            bullets.remove(self)

def main():
    global clock, window, fullscreen, health, mouse, last_time, dt, dt2

    clock = pygame.time.Clock()
    pygame.event.set_allowed((QUIT, KEYDOWN))

    if not music_muted:
        combat_music.play(-1)
    while True:
        dt = (time.time() - last_time) * (60 * slow_motion)
        if dt == 0:
            dt2 = 0
        else:
            dt2 = 1 / dt
        last_time = time.time()

        for event in pygame.event.get():
            if event.type == KEYDOWN:
                if event.key == pygame.K_f:
                    if fullscreen:
                        window = pygame.display.set_mode((960, 540), DOUBLEBUF, 16)
                        fullscreen = False
                    else:
                        window = pygame.display.set_mode((1920, 1080), DOUBLEBUF | FULLSCREEN, 16)
                        fullscreen = True
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        keys_pressed = pygame.key.get_pressed()
        mouse = pygame.Vector2(pygame.mouse.get_pos())
        width, height = pygame.display.get_window_size()
        mouse.x /= width / display.get_width()
        mouse.y /= height / display.get_height()

        if editor_enabled:
            tick_editor(keys_pressed)
        animate_player(keys_pressed)
        tick_player(keys_pressed)
        tick_enemies()
        if not zone_disabled:
            tick_zone()
        move_camera(keys_pressed)
        render_display()
        window.blit(pygame.transform.scale(display, window.get_size()), (0, 0))
        pygame.display.flip()

        clock.tick(framerate)

def generate_level(rows, columns):
    global level, max_camera, true_player, player, true_camera, camera, bgs

    level = []

    generate_row(columns, 1, 1, 1)
    for _ in range(rows - 2):
        generate_row(columns, 1, 0, 1)
    generate_row(columns, 1, 1, 1)

    true_player = pygame.Vector2(32, (16 * rows) - 56)
    player = pygame.Rect(math.floor(true_player.x), math.floor(true_player.y), 16, 40)
    true_camera = pygame.Vector2()
    true_camera.x = (player.x + (player.width / 2)) - (display.get_width() / 2)
    true_camera.y = (player.y + (player.height / 2)) - (display.get_height() / 2)
    camera = pygame.Vector2(int(true_camera.x), int(true_camera.y))

def generate_row(length, start, middle, end):
    global level

    row = [start]
    row.extend([middle for _ in range(length - 2)])
    row.append(end)

    level.append(row)

def load_level_rects():
    global level_rects

    level_rects = []

    y = 0
    for row in level:
        x = 0
        for tile in row:
            if tile > 0:
                level_rects.append(pygame.Rect(x, y, 16, 16))
            else:
                level_rects.append(False)
            x += 16
        y += 16

def tick_editor(keys_pressed):
    global editor, e_pressed, brush, cur_brush, minus_pressed, equals_pressed, brush_mode, level

    if keys_pressed[pygame.K_e] and not e_pressed:
        if editor:
            editor = False
            cur_brush = 0
            load_level_rects()
        else:
            editor = True
            cur_brush = 1

        e_pressed = True

    if not keys_pressed[pygame.K_e]:
        e_pressed = False

    if editor:
        brush = pygame.Vector2()
        brush.x = math.floor((mouse.x + camera.x) / 16) * 16
        brush.y = math.floor((mouse.y + camera.y) / 16) * 16

        if keys_pressed[pygame.K_MINUS] and not minus_pressed:
            cur_brush -= 1
            if cur_brush < 1:
                cur_brush = len(tileset_images)
            minus_pressed = True
        if not keys_pressed[pygame.K_MINUS]:
            minus_pressed = False
        if keys_pressed[pygame.K_EQUALS] and not equals_pressed:
            cur_brush += 1
            if cur_brush > len(tileset_images):
                cur_brush = 1
            equals_pressed = True
        if not keys_pressed[pygame.K_EQUALS]:
            equals_pressed = False

        if pygame.mouse.get_pressed()[0]:
            if brush_mode == "":
                if level[math.floor(brush.y / 16)][math.floor(brush.x / 16)] == cur_brush:
                    brush_mode = "remove"
                else:
                    brush_mode = "place"

            if brush_mode == "remove" and level[math.floor(brush.y / 16)][math.floor(brush.x / 16)] == cur_brush:
                level[math.floor(brush.y / 16)][math.floor(brush.x / 16)] = 0
            elif brush_mode == "place":
                level[math.floor(brush.y / 16)][math.floor(brush.x / 16)] = cur_brush
        else:
            brush_mode = ""

        if keys_pressed[pygame.K_8]:
            save_level(1)
        if keys_pressed[pygame.K_9]:
            save_level(2)
        if keys_pressed[pygame.K_0]:
            save_level(3)
        if keys_pressed[pygame.K_1]:
            load_level(1)
            load_level_rects()
        if keys_pressed[pygame.K_2]:
            load_level(2)
            load_level_rects()
        if keys_pressed[pygame.K_3]:
            load_level(3)
            load_level_rects()

def save_level(level_id):
    level_file = open(f'levels/{level_id}.txt', 'w')
    for row in level:
        for tile in row:
            level_file.write(f"{tile}, ")
    level_file.close()

def load_level(level_id):
    level_file = open(f'levels/{level_id}.txt', 'r')
    level.clear()
    row_ = []
    for tile in level_file.read().split(", "):
        if tile != "":
            row_.append(int(tile))
        if len(row_) == level_rows:
            level.append(row_)
            row_ = []

def animate_player(keys_pressed):
    global player_animation, player_images, player_frame_duration, player_frame, player_animation_frame

    if not editor:
        if not grounded:
            set_animation("jump")
            if wall_sliding:
                set_animation("wall_slide")
            if attacked:
                set_animation("attack")
        elif keys_pressed[pygame.K_a] or keys_pressed[pygame.K_d]:
            set_animation("run")
            if keys_pressed[pygame.K_a] and keys_pressed[pygame.K_d]:
                set_animation("idle")
        else:
            set_animation("idle")

        if player_animation == "jump":
            if velocity > 0:
                player_animation_frame = 0
            if velocity < 0:
                player_animation_frame = 1
            if velocity < -5:
                player_animation_frame = 2
        elif player_animation == "wall_slide":
            pass
        else:
            if time.time() - player_frame >= player_frame_duration * slow_motion_multiplier:
                if player_animation == "run":
                    if player_animation_frame == 0:
                        walk_01_sound.play()
                    elif player_animation_frame == 4:
                        walk_02_sound.play()
                player_animation_frame += 1
                player_frame = time.time()
                if player_animation == "attack" and player_animation_frame == 3:
                    set_animation("jump")

            if player_animation_frame == max_frame:
                player_animation_frame = 0

def set_animation(animation):
    global player_animation, player_images, player_frame_duration, player_animation_frame, player_frame, max_frame

    # 0.016 seconds in one frame
    if player_animation != animation:
        player_animation = animation
        if animation == "idle":
            player_images = player_idle_images
            player_frame_duration = 0.016 * 8
            max_frame = 6
        elif animation == "run":
            player_images = player_run_images
            player_frame_duration = 0.016 * 4
            max_frame = 7
        elif animation == "jump":
            player_images = player_jump_images
        elif animation == "wall_slide":
            player_images = player_wall_slide_image
        elif animation == "attack":
            player_images = player_attack_images
            player_frame_duration = 0.016 * 8
            max_frame = 2
        player_frame = 0
        player_animation_frame = 0

def tick_player(keys_pressed):
    global wall_sliding, wall_slide_dir, wall_slide_sound_playing, true_velocity, velocity, player_speed, player_flipped, grounded, landed, mouse_pressed, line_start, line_end, line_length, player_angle, launch, attacking, attacked, hit, health, hurt_time, zone_time, kills, zone_size, score, slow_motion, slow_motion_multiplier

    if not editor:
        if keys_pressed[pygame.K_r]:
            true_player.x, true_player.y = 16, (16 * level_rows) - 56
            player.x = math.floor(true_player.x)
            player.y = math.floor(true_player.y)

        bullets_in_range = []
        for bullet in bullets:
            distance = math.sqrt((bullet.x - player.x) ** 2 + (bullet.y - player.y) ** 2)
            if distance <= 80:
                bullets_in_range.append(True)
            else:
                bullets_in_range.append(False)
        if True in bullets_in_range:
            target_slow_motion = 0.5
        else:
            target_slow_motion = 1
        slow_motion += (target_slow_motion - slow_motion) / 12
        slow_motion_multiplier = 1 / slow_motion

        if pygame.mouse.get_pressed()[0] and not mouse_pressed and not attacking:
            line_start = mouse
            mouse_pressed = True
        if mouse_pressed:
            line_end = mouse
            player_angle = math.atan2(line_end.x - line_start.x, line_end.y - line_start.y)
            line_length = math.sqrt((line_end.x - line_start.x) ** 2 + (line_end.y - line_start.y) ** 2)
        if not pygame.mouse.get_pressed()[0] and mouse_pressed:
            line_length = math.sqrt((line_end.x - line_start.x) ** 2 + (line_end.y - line_start.y) ** 2)
            if line_length > 96:
                line_length = 96
            if line_length > 32:
                player_angle = math.atan2(line_end.x - line_start.x, line_end.y - line_start.y)
                launch.x = math.sin(player_angle) * line_length / 8
                player_speed = abs(launch.x) / launch.x
                launch.y = math.cos(player_angle) * line_length / 8
                true_velocity = launch.y * -1
                if wall_sliding:
                    wall_sliding = False
                attacking = True
                grounded = False
                landed = False
                jump_sound.play()
            mouse_pressed = False

        if wall_sliding:
            player.x = math.floor(true_player.x)
            player.y = math.floor(true_player.y)
            if wall_slide_dir == "left":
                true_player.x -= 1
                player.x = math.floor(true_player.x)
                if not collide_level(player):
                    wall_sliding = False
                    true_velocity = -1
                true_player.x += 1
                player.x = math.floor(true_player.x)
                wall_slide_left_particles.x = player.x
                wall_slide_left_particles.y = player.y
                wall_slide_left_particles.append_particles(1)
            elif wall_slide_dir == "right":
                true_player.x += 1
                player.x = math.floor(true_player.x)
                if not collide_level(player):
                    wall_sliding = False
                    true_velocity = -1
                true_player.x -= 1
                player.x = math.floor(true_player.x)
                wall_slide_right_particles.x = player.x + player.width - 1
                wall_slide_right_particles.y = player.y
                wall_slide_right_particles.append_particles(1)
            if (keys_pressed[pygame.K_a] and not player_flipped) or (keys_pressed[pygame.K_d] and player_flipped):
                wall_sliding = False
                true_velocity = 8
                jump_sound.play()
            true_player.y += 1 * dt
            player.y = math.floor(true_player.y)
            if collide_level(player):
                true_player.y -= 1
                player.y = math.floor(true_player.y)
                true_velocity = 0
                wall_sliding = False
                landed = True
                attacking = False
                attacked = False
                land_02_sound.play()
            elif not wall_slide_sound_playing:
                wall_slide_sound.play(-1)
                wall_slide_sound_playing = True
        else:
            wall_slide_sound.stop()
            wall_slide_sound_playing = False

            if attacking:
                true_player.x += launch.x * dt
                player.x = math.floor(true_player.x)
                if collide_level(player):
                    while collide_level(player):
                        true_player.x -= player_speed
                        player.x = math.floor(true_player.x)
                        if player_speed < 0:
                            if not grounded and wall_slide_dir != "left":
                                wall_sliding = True
                                attacking = False
                                attacked = False
                                wall_slide_dir = "left"
                                wall_grab_sound.play()
                        else:
                            if not grounded and wall_slide_dir != "right":
                                wall_sliding = True
                                attacking = False
                                attacked = False
                                wall_slide_dir = "right"
                                wall_grab_sound.play()
                    launch.x = 0
                if player_speed == 1:
                    player_flipped = False
                else:
                    player_flipped = True
            else:
                if keys_pressed[pygame.K_a]:
                    true_player.x -= 4 * dt
                    player.x = math.floor(true_player.x)
                    player_speed = -1
                    player_flipped = True
                if keys_pressed[pygame.K_d]:
                    true_player.x += 4 * dt
                    player.x = math.floor(true_player.x)
                    player_speed = 1
                    player_flipped = False

            if collide_level(player):
                while collide_level(player):
                    true_player.x -= player_speed
                    player.x = math.floor(true_player.x)
                if player_speed < 0:
                    if not grounded and wall_slide_dir != "left":
                        wall_sliding = True
                        attacking = False
                        attacked = False
                        wall_slide_dir = "left"
                        wall_grab_sound.play()
                else:
                    if not grounded and wall_slide_dir != "right":
                        wall_sliding = True
                        attacking = False
                        attacked = False
                        wall_slide_dir = "right"
                        wall_grab_sound.play()

            if keys_pressed[pygame.K_w] and grounded:
                true_velocity = 8
                grounded = False
                landed = False
                jump_sound.play()

            if grounded:
                player.y += 1
                if not collide_level(player):
                    grounded = False
                    landed = False
                player.y -= 1
            else:
                true_velocity -= 0.5 * dt
                max_velocity = -10 * dt2
                if true_velocity < max_velocity:
                    true_velocity = max_velocity
                velocity = true_velocity * dt
                true_player.y -= velocity
                player.y = math.floor(true_player.y)

                if collide_level(player):
                    if velocity == 0:
                        y = 0
                    else:
                        y = abs(velocity) / velocity
                    while collide_level(player):
                        true_player.y += y
                        player.y = math.floor(true_player.y)
                    true_velocity = 0
                    if y < 0:
                        grounded = True
                        attacking = False
                        attacked = False
                        wall_slide_dir = ""
                        if not landed:
                            landed = True
                            land_01_sound.play()

        if player.colliderect(damage_zone[0]) or player.colliderect(damage_zone[1]):
            if zone_time == -1:
                zone_time = time.time()
        else:
            zone_time = -1
        if time.time() - zone_time > 3 and zone_time != -1:
            health -= 0.1
            if health <= 0:
                health = 0
                hurt_time = -1
                pygame.quit()
                sys.exit()
            else:
                hurt_time = time.time()

        for bullet in bullets:
            if player.colliderect(pygame.Rect(bullet.x, bullet.y, 6, 6)):
                health -= 3
                score -= 5
                if health <= 0:
                    health = 0
                    hurt_time = -1
                    pygame.quit()
                    sys.exit()
                else:
                    hurt_time = time.time()
                    player_blood_particles.x = player.x + player.width / 2
                    player_blood_particles.y = player.y + player.height / 2
                    player_blood_particles.append_particles(randint(16, 32))
                    if randint(1, 2) == 1:
                        hurt_01_sound.play()
                    else:
                        hurt_02_sound.play()
                bullets.remove(bullet)
        if time.time() - hurt_time > 3 and hurt_time != -1 and zone_time == -1:
            health += 0.25
            if health > 100:
                health = 100
                hurt_time = -1

def collide_level(target_rect):
    for rect in level_rects:
        if rect and target_rect.colliderect(rect):
            return True

    return False

def tick_enemies():
    global attacked, health, zone_size, kills, score

    for enemy in enemies:
        if enemy.alive:
            if attacking and not attacked:
                rect = pygame.Rect(enemy.x, enemy.y, enemy.width, enemy.height)
                if rect.colliderect(player):
                    enemy.health -= 25
                    score += 10
                    if randint(1, 2) == 1:
                        sword_01_sound.play()
                    else:
                        sword_02_sound.play()
                    blood_particles.x = enemy.x + (enemy.width / 2)
                    blood_particles.y = enemy.y + (enemy.height / 2)
                    blood_particles.append_particles(randint(16, 32))
                    if randint(1, 2) == 1:
                        monster_hurt_01_sound.play()
                    else:
                        monster_hurt_02_sound.play()
                    if enemy.health <= 0:
                        enemy.alive = False
                        enemy.death_time = time.time()
                        kills += 1
                        score += 100
                        health += 10
                        if health > 100:
                            health = 100
                        zone_size -= 50
                        if zone_size < 0:
                            zone_size = 0
                        enemy.respawn_time = randint(750, 1000) / 100
                    enemy.hurt_time = time.time()
                    attacked = True

            distance = math.sqrt((enemy.x - player.x) ** 2 + (enemy.y - player.y) ** 2)
            if distance < 256:
                x = player.x + player.width / 2
                y = player.y + player.height / 2
                enemy.angle = math.atan2(x - enemy.x, y - enemy.y)
                if time.time() - enemy.fire_time >= 1 * slow_motion_multiplier:
                    bullets.append(Bullet((enemy.x, enemy.y), enemy.angle))
                    if randint(1, 2) == 1:
                        fire_01_sound.play()
                    else:
                        fire_02_sound.play()
                    enemy.fire_time = time.time()
        else:
            if time.time() - enemy.death_time > enemy.respawn_time:
                enemy.alive = True
                enemy.health = 100
                enemy.death_time = 0
                enemy.respawn_time = 0

        if time.time() - enemy.hurt_time >= 0.25 * slow_motion_multiplier and enemy.hurt_time != -1:
                    if randint(1, 2) == 1:
                        if enemy.health > 0:
                            growl_01_sound.play()
                        else:
                            monster_death_01_sound.play()
                    else:
                        if enemy.health > 0:
                            growl_02_sound.play()
                        else:
                            monster_death_02_sound.play()
                    enemy.hurt_time = -1

    for bullet in bullets:
        bullet.tick()
        rect = pygame.Rect(bullet.x, bullet.y, 6, 6)
        if collide_level(rect):
            bullets.remove(bullet)

def tick_zone():
    global zone_size, dt

    zone_size += 0.1 * dt
    damage_zone[0].width = 16 + zone_size
    damage_zone[0].x = (16 * level_columns) - 16 - zone_size
    damage_zone[1].width = 16 + zone_size

def move_camera(keys_pressed):
    global true_camera, camera

    if editor:
        if keys_pressed[pygame.K_w]:
            true_camera.y -= 4 * dt
        if keys_pressed[pygame.K_a]:
            true_camera.x -= 4 * dt
        if keys_pressed[pygame.K_s]:
            true_camera.y += 4 * dt
        if keys_pressed[pygame.K_d]:
            true_camera.x += 4 * dt
    elif pygame.mouse.get_pressed()[2]:
        true_camera.x += (((player.x - camera.x) - ((display.get_width() / 2) - (player.width / 2)) + (mouse.x - (display.get_width() / 2))) / 16) * dt
        true_camera.y += (((player.y - camera.y) - ((display.get_height() / 2) - (player.height / 2)) + (mouse.y - (display.get_height() / 2))) / 16) * dt
    else:
        true_camera.x += (((player.x - camera.x) - ((display.get_width() / 2) - (player.width / 2))) / 12) * dt
        true_camera.y += (((player.y - camera.y) - ((display.get_height() / 2) - (player.height / 2))) / 12) * dt

    camera.x, camera.y = int(true_camera.x), int(true_camera.y)

def rotate_points(points, angle, origin, offset):
    rotated_points = []

    for point in points:
        offset_point = point
        offset_point.x -= origin.x
        offset_point.y -= origin.y
        rotated_point = offset_point.rotate_rad(angle)
        rotated_point.x += offset.x
        rotated_point.y += offset.y

        rotated_points.append(rotated_point)

    return rotated_points

def render_display():
    global slow_motion_bars_size

    display.fill((128, 128, 128))

    render_enemies()
    render_player()
    if len(blood_particles.particles) > 0:
        blood_particles.tick(level_rects, dt)
        blood_particles.render(display, (172, 4, 4), camera)
    if len(player_blood_particles.particles) > 0:
        player_blood_particles.tick(level_rects, dt)
        player_blood_particles.render(display, (172, 4, 4), camera)
    render_bullets()
    render_level()
    if len(wall_slide_left_particles.particles) > 0:
        wall_slide_left_particles.tick(level_rects, dt)
        wall_slide_left_particles.render(display, (40, 44, 60), camera)
    if len(wall_slide_right_particles.particles) > 0:
        wall_slide_right_particles.tick(level_rects, dt)
        wall_slide_right_particles.render(display, (40, 44, 60), camera)
    rect = damage_zone[0]
    draw_alpha_rect(display, (255, 0, 0), pygame.Rect(rect.x - camera.x, rect.y - camera.y, rect.width, rect.height), 128)
    rect = damage_zone[1]
    draw_alpha_rect(display, (255, 0, 0), pygame.Rect(rect.x - camera.x, rect.y - camera.y, rect.width, rect.height), 128)
    render_editor_brush()
    if slow_motion < 0.75:
        target_slow_motion_bars_size = 32
    else:
        target_slow_motion_bars_size = 0
    slow_motion_bars_size += (target_slow_motion_bars_size - slow_motion_bars_size) / 8 * dt
    slow_motion_bars = [pygame.Rect(0, 0, 384, slow_motion_bars_size), pygame.Rect(0, 217 - slow_motion_bars_size, 384, slow_motion_bars_size)]
    pygame.draw.rect(display, (0, 0, 0), slow_motion_bars[0])
    pygame.draw.rect(display, (0, 0, 0), slow_motion_bars[1])
    render_health()

    if mouse_pressed:
        offset_x = 6
        offset_y = int(line_length / 3)
        point_2 = pygame.Vector2(line_start.x - offset_x, line_start.y + offset_y)
        point_4 = pygame.Vector2(line_start.x + offset_x, line_start.y + offset_y)
        rotated_point_2, rotated_point_4 = rotate_points((point_2, point_4), player_angle * -1, line_start, line_start)
        pygame.draw.polygon(display, (255, 255, 255), (line_start, rotated_point_2, line_end, rotated_point_4))
    if not crosshair_disabled:
        display.blit(crosshair_image, (mouse.x - 8, mouse.y - 8))

    if show_fps:
        text.render(display, f"FPS: {round(clock.get_fps())}", 'assets/font.ttf', 16, (255, 255, 255), (2, -2), 128)
    text.render_centered(display, f"{score}", 'assets/font.ttf', 48, (255, 255, 255), (display.get_width() / 2, 16))
    current_time = time.time() - start_time
    minutes = math.floor(current_time / 60)
    seconds = math.floor(current_time - minutes * 60)
    if seconds < 10:
        seconds = f"0{seconds}"
    text.render_centered(display, f"{minutes}:{seconds}", 'assets/font.ttf', 32, (255, 255, 255), (display.get_width() / 2, 40), 128)
    text.render(display, f"Life: {int(health)}", 'assets/font.ttf', 16, (255, 255, 255), (15, 190))
    text.render(display, f"Kills: {kills}", 'assets/font.ttf', 16, (255, 255, 255), (89, 199))

def render_enemies():
    for enemy in enemies:
        if enemy.alive:
            enemy.render(display)

def render_bullets():
    for bullet in bullets:
        bullet_image = bullet_images[0]
        bullet_image.set_colorkey((255, 0, 255))
        display.blit(bullet_image, ((bullet.x - camera.x) - 3, (bullet.y - camera.y) - 3))

def render_player():
    x = player.x - camera.x
    y = player.y - camera.y
    # if player_animation == "idle":
    if False:
        player_image_parts = [player_idle_helmet_images[player_animation_frame], player_idle_jacket_images[player_animation_frame], player_idle_jumpsuit_images[player_animation_frame]]
        for image in player_image_parts:
            player_image = pygame.transform.flip(image, player_flipped, False)
            player_image.set_colorkey((255, 0, 255))
            display.blit(player_image, (x - 40, y - 44))
    else:
        player_image = pygame.transform.flip(player_images[player_animation_frame], player_flipped, False)
        player_image.set_colorkey((255, 0, 255))
        display.blit(player_image, (x - 40, y - 44))
    # pygame.draw.rect(display, (255, 0, 0), pygame.Rect(x, y, player.width, player.height), 1)

def render_level():
    y = 0
    for row in level:
        x = 0
        for tile in row:
            if tile > 0:
                tile_image = tileset_images[tile - 1]
                display.blit(tile_image, (x - camera.x, y - camera.y))
            x += 16
        y += 16

def draw_alpha_rect(surface, color, rect, alpha):
    alpha_rect = pygame.Surface((rect.width, rect.height))
    alpha_rect.fill(color)
    alpha_rect.set_alpha(alpha)
    surface.blit(alpha_rect, (rect.x, rect.y))

def render_editor_brush():
    if editor:
        blit_alpha(display, tileset_images[cur_brush - 1], (brush.x - camera.x, brush.y - camera.y), 128)
        pygame.draw.rect(display, (255, 255, 255), pygame.Rect(brush.x - camera.x - 2, brush.y - camera.y - 2, 20, 20), 2)

def blit_alpha(surface, image, position, alpha):
    alpha_image = pygame.Surface(image.get_size())
    alpha_image.blit(image, (0, 0))
    alpha_image.set_alpha(alpha)
    surface.blit(alpha_image, position)

def render_health():
    display.blit(health_bar_image, (16, 202))
    health_bar_fill_cropped_image = pygame.Surface((72, 8))
    health_bar_fill_cropped_image.fill((255, 0, 255))
    crop = math.floor((100 - health) / 10) * 7
    health_bar_fill_cropped_image.blit(health_bar_fill_image, (0, 0), (0, 0, 70 - crop, 8))
    health_bar_fill_cropped_image.set_colorkey((255, 0, 255))
    display.blit(health_bar_fill_cropped_image, (16, 202))
    health_head_image = health_heads_images[0]
    if health > 0:
        health_head_image = health_heads_images[3]
    if health > 25:
        health_head_image = health_heads_images[2]
    if health > 50:
        health_head_image = health_heads_images[1]
    if health > 75:
        health_head_image = health_heads_images[0]
    health_head_image.set_colorkey((255, 0, 255))
    display.blit(health_head_image, (4, 200))

level_rows, level_columns = 96, 96
damage_zone = [pygame.Rect(0, 0, 0, 16 * level_rows), pygame.Rect(0, 0, 0, 16 * level_rows)]
enemies = []
enemies.append(Enemy(1, pygame.Rect(176 + 512, (16 * level_rows) - 45, 16, 40)))
generate_level(level_rows, level_columns)
load_level(1)
load_level_rects()

if __name__ == "__main__":
    main()
