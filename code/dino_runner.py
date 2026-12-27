from pyray import *
import random

init_window(1280,720,b'dino_runner')
init_audio_device()
set_target_fps(60)

#loading dino textures
dino_texture_run0 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run0.png')
dino_texture_run1 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run1.png')
dino_texture_jump = load_texture(b'/home/megha/projects/dino_runnner/images/dino/jump.png')

#load audio
jump_sound = load_sound(b'/home/megha/projects/dino_runnner/audio/jump.wav')
music = load_music_stream(b'/home/megha/projects/dino_runnner/audio/music.mp3')
set_music_volume(music, 0.5)
play_music_stream(music)

#cactus textures
cactus_textures = []
for i in range(4):
    path = f'/home/megha/projects/dino_runnner/images/cactii/cactus{i}.png'
    cactus_textures.append(load_texture(path.encode()))

#print(cactus0_texture.width, cactus0_texture.height)  22*34

#dino variables
dino_y = 568
velocity_y = 0
gravity = 1000  #dinos downward speed
is_jumping = False

#cactus coordinates
cactus_x = []
x = 1280
for i in range(4):
    cactus_x.append(x)
    x += random.randint(400,1100)

cactus_y = 566  #600 - 34
cactus_speed = 350

#animation variables
current_frame = 0
frame_timer = 0
frame_duration = 0.15

print(dino_texture_run0.width, dino_texture_run0.height)

game_over = False

#score variables
score = 0

while not window_should_close():
    dt = get_frame_time()
    update_music_stream(music)
    if not game_over:

        #update animation timer
        frame_timer += dt

        #increase score
        score += 10 * dt

        #cactus speed
        cactus_speed += 5 * dt

        #dino animation speed
        frame_duration = max(0.05, 0.15 - score * 0.001)

        #switch running frame
        if frame_timer >= frame_duration:
            current_frame = 1 - current_frame
            frame_timer = 0

        #jumping
        if is_key_pressed(KeyboardKey.KEY_SPACE) and not is_jumping:
            velocity_y = -500
            is_jumping = True
            play_sound(jump_sound)

        #trajectory
        if is_jumping:
            velocity_y += gravity * dt
            dino_y += velocity_y * dt

            #landing
            if dino_y >= 568:
                dino_y = 568
                velocity_y = 0
                is_jumping = False

        #collision rectangles
        dino_rect = Rectangle(0, dino_y, 48, 32)

        #move and check all four cactus
        for i in range(4):
            cactus = cactus_textures[i]
            cactus_x[i] -= cactus_speed * dt

            #send it back to the right, behind the others
            if cactus_x[i] + cactus.width < 0:
                cactus_x[i] = max(1280, max(cactus_x)) + random.randint(400, 1100)

            cactus_rect = Rectangle(cactus_x[i], 600 - cactus.height, cactus.width, cactus.height)
            if check_collision_recs(dino_rect, cactus_rect):
                game_over = True
                stop_music_stream(music)

    #restart
    elif is_key_pressed(KeyboardKey.KEY_R):
        dino_y = 568
        velocity_y = 0
        is_jumping = False
        x = 1280
        for i in range(4):
            cactus_x[i] = x
            x += random.randint(400, 1100)
            
        score = 0
        cactus_speed = 350
        game_over = False
        play_music_stream(music)
   
    begin_drawing()
    clear_background(RAYWHITE)

    #choose sprite
    if is_jumping:
        texture = dino_texture_jump
    elif current_frame == 0:
        texture = dino_texture_run0
    else:
        texture = dino_texture_run1
    
    draw_texture(texture,0,int(dino_y),WHITE)

    for i in range(4):
        cactus = cactus_textures[i]
        draw_texture(cactus, int(cactus_x[i]), 600 - cactus.height, WHITE)

    draw_line(0,600,1280,600,BLACK)
    if game_over:
        draw_text("GAME OVER", 500, 300, 50, BLACK)
        draw_text("Press R to restart", 520, 370, 25, GRAY)

    draw_text(f'Score: {int(score)}', 1100, 20, 30, BLACK)
    end_drawing()

unload_sound(jump_sound)
unload_music_stream(music)
close_audio_device()
close_window() 