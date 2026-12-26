from pyray import *
init_window(1280,720,b'dino_runner')
set_target_fps(60)

#loading textures
dino_texture_run0 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run0.png')
dino_texture_run1 = load_texture(b'/home/megha/projects/dino_runnner/images/dino/run1.png')
dino_texture_jump = load_texture(b'/home/megha/projects/dino_runnner/images/dino/jump.png')

#setting variables
dino_y = 568
velocity_y = 0
gravity = 1000
is_jumping = False

#animation variables
current_frame = 0
frame_timer = 0
frame_duration = 0.15

print(dino_texture_run0.width, dino_texture_run0.height)
while not window_should_close():
    #update animation timer
    frame_timer += get_frame_time()

    #switch running frame
    if frame_timer >= frame_duration:
        if current_frame == 0:
            current_frame = 1
        else:
            current_frame = 0
        frame_timer = 0
    begin_drawing()
    clear_background(RAYWHITE)

    #display running animation
    if current_frame == 0:
        draw_texture(dino_texture_run0, 0, dino_y, WHITE)
    else:
        draw_texture(dino_texture_run1, 0, dino_y, WHITE)
    #draw_texture(dino_texture_run0,10,568,WHITE)
    draw_line(0,600,1280,600,BLACK)
    end_drawing()
close_window() 