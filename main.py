import turtle
import keyboard

# Create screen

is_running = True
while is_running:
    screen = turtle.Screen()
    screen.setup(500, 500)
    screen.bgcolor('white')
    
    if(keyboard.read_key() == 'e'):
        is_running = False


    