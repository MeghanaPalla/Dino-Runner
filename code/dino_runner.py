from pyray import *
init_window(1280,720,b'dino_runner')
set_target_fps(60)

#loading dino textures
dino_texture_run0 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run0.png')
dino_texture_run1 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run1.png')
dino_texture_jump = load_texture(b'/home/megha/projects/dino_runnner/images/dino/jump.png')
#cactus textures
cactus0_texture = load_texture(b'/home/megha/projects/dino_runnner/images/cactii/cactus0.png')
print(cactus0_texture.width, cactus0_texture.height)

#dino variables
dino_y = 568
velocity_y = 0
gravity = 1000  #dinos downward speed
is_jumping = False

#cactus coordinates
cactus_x = 1280
cactus_y = 566
cactus_speed = 350

#animation variables
current_frame = 0
frame_timer = 0
frame_duration = 0.15

print(dino_texture_run0.width, dino_texture_run0.height)
while not window_should_close():
    dt = get_frame_time()
    cactus_x -= cactus_speed * dt
    #send cactus back to the right
    if cactus_x + cactus0_texture.width < 0:
        cactus_x = 1280
    #update animation timer
    frame_timer += dt

    #switch running frame
    if frame_timer >= frame_duration:
        if current_frame == 0:
            current_frame = 1
        else:
            current_frame = 0
        frame_timer = 0

    #jumping
    if is_key_pressed(KeyboardKey.KEY_SPACE) and not is_jumping:
        velocity_y = -500
        is_jumping = True

    #trajectory
    if is_jumping:
        velocity_y += gravity * dt
        dino_y += velocity_y * dt

        #landing
        if dino_y >= 568:
            dino_y = 568
            velocity_y = 0
            is_jumping = False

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
    draw_texture(cactus0_texture,int(cactus_x), cactus_y, WHITE)
    draw_line(0,600,1280,600,BLACK)
    end_drawing()
close_window() 