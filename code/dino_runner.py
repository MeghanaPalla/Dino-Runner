from pyray import *
init_window(1280,720,b'dino_runner')
set_target_fps(60)
while not window_should_close():
    begin_drawing()
    clear_background(RAYWHITE)
    draw_line(0,600,1280,600,BLACK)
    end_drawing()
close_window() 