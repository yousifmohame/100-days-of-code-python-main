from turtle import Screen, Turtle
import random
timmy = Turtle()
screen = Screen()
timmy.shape("classic")
screen.resetscreen()
screen.colormode(255)
# for _ in range(4):
#     timmy.forward(100)
#     timmy.left(90)

# for _ in range(15):
#     timmy.forward(10)
#     timmy.color("white")
#     timmy.forward(10)
#     timmy.color("black")

# for _ in range(10):
#     timmy.forward(10)
#     timmy.pendown()
#     timmy.forward(10)
#     timmy.penup()

# def randon_color():
#     r = random.randint(000, 255)
#     g = random.randint(000, 255)
#     b = random.randint(000, 255)

#     random_color = (r, g, b)
#     return random_color

# def draw_shape(num_sides):
#     color_r = randon_color()
#     angle = 360 / num_sides
#     for _ in range(num_sides):
#         timmy.color((color_r))
#         timmy.forward(100)
#         timmy.right(angle)

# for _ in range(3, 11):
#     draw_shape(_)


# def randon_color():
#     r = random.randint(000, 255)
#     g = random.randint(000, 255)
#     b = random.randint(000, 255)

#     random_color = (r, g, b)
#     return random_color

# def draw_random_walk():
#     color_r = randon_color()
#     walks = [0, 90, 180, 270]
#     angle = random.choice(walks)
#     timmy.pensize(15)
#     timmy.speed(4)
#     timmy.color((color_r))
#     timmy.forward(50)
#     timmy.setheading(angle)


# def randon_color():
#     r = random.randint(000, 255)
#     g = random.randint(000, 255)
#     b = random.randint(000, 255)

#     random_color = (r, g, b)
#     return random_color

# def draw_circles(position):
#     color_r = randon_color()
#     angle = position
#     timmy.speed("fastest")
#     timmy.color((color_r))
#     timmy.circle(100)
#     timmy.setheading(angle)

# position = 0

# for _ in range(72):
#     position += 5
#     draw_circles(position)


# def randon_color():
#     r = random.randint(000, 255)
#     g = random.randint(000, 255)
#     b = random.randint(000, 255)

#     random_color = (r, g, b)
#     return random_color

# for _ in range(50):
    
#     timmy.color("white")
#     timmy.pencolor(randon_color())
#     timmy.dot(20)
#     timmy.forward(50)

timmy.penup()
start_x_point = timmy.setx(-250.00)
start_y_point = timmy.sety(-220.00)

def randon_color():
    r = random.randint(000, 255)
    g = random.randint(000, 255)
    b = random.randint(000, 255)

    random_color = (r, g, b)
    return random_color

timmy.hideturtle()
timmy.speed("fastest")

dot_num = 100

for num in range(1, dot_num + 1):
    timmy.forward(50)
    timmy.pendown()
    timmy.dot(20, randon_color())
    timmy.penup()
    if num % 10 == 0:
        timmy.setheading(90)
        timmy.forward(50)

        if (num // 10) % 2 == 0:
            timmy.setheading(0)
        else:
            timmy.setheading(180)


screen.exitonclick()