import turtle

#setup screen
screen = turtle.Screen()
screen.setup(width=700, height=600)
screen.bgcolor("#80abff")
screen.title("Thank You Card")
screen.tracer(0)  # Turn off auto-updates for smooth animation

#input
soldier_name = input("Enter the soldier's name: ")

#registeres flag images
screen.addshape("flag.gif")

#frames for saluting
salute_frames = ["salute1.gif", "salute2.gif", "salute3.gif", "salute4.gif"]
for frame in salute_frames:
    screen.addshape(frame)

#drawing text
def draw_text(t, x, y, text, font_size, color="white", font_style="bold"):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.write(text, align="center", font=("Arial", font_size, font_style))

#draw flagpole
def draw_pole(t, base_x, base_y, pole_height):
    t.penup()
    t.goto(base_x, base_y)
    t.pendown()
    t.pensize(4)
    t.color("silver")
    t.setheading(90)          
    t.forward(pole_height)
    t.dot(10, "gold")
    t.penup()

#flag rising up
def raise_flag(flag_turtle, pole_x, start_y, end_y, steps=60):
    flag_offset_x = pole_x + 82

    def step_up(current_step):
        if current_step > steps:
            # Flag is done raising — start the salute animation
            animate_salute(0)
            return
        current_y = start_y + (end_y - start_y) * (current_step / steps)
        flag_turtle.goto(flag_offset_x, current_y)
        screen.update()
        screen.ontimer(lambda: step_up(current_step + 1), 30)

    step_up(0)

#penguin saluting
def animate_salute(frame_index):
    salute_t.shape(salute_frames[frame_index])
    screen.update()
    next_frame = frame_index + 1
    if next_frame < len(salute_frames):
        screen.ontimer(lambda: animate_salute(next_frame), 150)

star_pen = turtle.Turtle()
star_pen.hideturtle()
star_pen.speed(0)

#list of positions for different things
star_positions = [
    (-300, 250), (-260, 200), (-320, 150), (-280, 100),
    ( 300, 250), ( 260, 200), ( 320, 150), ( 280, 100),
    (-300,-200), (-270,-250), ( 300,-200), ( 270,-250),
    (  0,  270), (-150, 260), ( 150, 260),
]
draw_stars(star_pen, star_positions)

#thank you at the top
text_pen = turtle.Turtle()
text_pen.hideturtle()
text_pen.speed(0)
draw_text(text_pen, 0, 220, f"Thank You, {soldier_name}!", 26, color="gold")

#line under title
text_pen.goto(-250, 210)
text_pen.pendown()
text_pen.pensize(2)
text_pen.color("gold")
text_pen.goto(250, 210)
text_pen.penup()

pole_pen = turtle.Turtle()
pole_pen.hideturtle()
pole_pen.speed(0)

pole_x    = -60    # Horizontal position of the pole
pole_base = -180   # Bottom of the pole (y)
pole_top  =  180   # Top of the pole (y)
draw_pole(pole_pen, pole_x, pole_base, pole_top - pole_base)

pole_pen.penup()
pole_pen.goto(pole_x - 15, pole_base)
pole_pen.pendown()
pole_pen.pensize(6)
pole_pen.color("gray")
pole_pen.goto(pole_x + 15, pole_base)
pole_pen.penup()

# penguin created first so flag renders on top of it
salute_t = turtle.Turtle()
salute_t.shape(salute_frames[0])
salute_t.penup()
salute_t.goto(pole_x + 160, pole_base + 100)

flag_t = turtle.Turtle()
flag_t.shape("flag.gif")
flag_t.penup()

flag_start_y = pole_base + 10
flag_end_y   = pole_top  - 50   
flag_t.goto(pole_x + 82, flag_start_y)

text_pen.penup()
text_pen.goto(-250, -215)
text_pen.pendown()
text_pen.pensize(2)
text_pen.color("gold")
text_pen.goto(250, -215)
text_pen.penup()

draw_text(text_pen, 0, -255, "For Your Service!", 22, color="white")

def restart():
    flag_t.goto(pole_x + 82, flag_start_y)
    salute_t.shape(salute_frames[0])
    screen.update()
    raise_flag(flag_t, pole_x, flag_start_y, flag_end_y)

screen.listen()
screen.onkey(restart, "space")

screen.update()

raise_flag(flag_t, pole_x, flag_start_y, flag_end_y)

screen.mainloop()