import tkinter as tk
import random


GAME_WIDTH = 600
GAME_HEIGHT = 600
SPEED = 100
SPACE_SIZE = 20
SNAKE_SIZE = 3
BACKGROUND_COLOR = "black"
SNAKE_COLOR = "green"
FOOD_COLOR = "red"

class Snake: 
    def __init__(self):
        self.body_size = SNAKE_SIZE
        self.coordinates = []
        self.squares = []
        
        for i in range(0, SNAKE_SIZE):
            self.coordinates.append([0, 0])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tags="snake")
            self.squares.append(square)

class Food:
    def __init__(self):
        x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE    
        self.coordinates = [x, y]
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tags="food")

def nextturn(snake, food):
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)

    snake.squares.insert(0, square)

    
    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text="score:{}".format(score))
        canvas.delete("food")
        food.__init__() 
    else:
        
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]


    if check_collision(snake):
        game_over()
    else:
        window.after(SPEED, nextturn, snake, food)

def change_direction(new_direction): 
    global direction
    if new_direction == 'left' and direction != 'right':
        direction = new_direction
    elif new_direction == 'right' and direction != 'left':
        direction = new_direction
    elif new_direction == 'up' and direction != 'down':
        direction = new_direction
    elif new_direction == 'down' and direction != 'up':
        direction = new_direction

def check_collision(snake):
    x, y = snake.coordinates[0]

    
    if x < 0 or x >= GAME_WIDTH:
        return True
    elif y < 0 or y >= GAME_HEIGHT:
        return True
    
    # Apni body se takrana
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
            
    return False

def game_over(): 
    canvas.delete("all")
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,font=('consolas', 70), text="GAME OVER", fill="red", tags="gameover")
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2 + 50,font=('consolas', 20), text="Press ENTER to Restart", fill="white", tags="gameover")

def restart_game(event=None):
    global score, direction
    
   
    canvas.delete("all")
    
   
    score = 0
    direction = "down"
    label.config(text="score:{}".format(score))
    
  
    global my_snake, my_food
    my_snake = Snake()
    my_food = Food()
    
    
    nextturn(my_snake, my_food)

window = tk.Tk()
window.title("snake game")
window.resizable(False, False)

score = 0
direction = "down" 

label = tk.Label(window, text="score:{}".format(score), font=('consolas', 40))
label.pack()

canvas = tk.Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

window.update() 


window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int((screen_width/2) - (window_width/2))
y = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{x}+{y}")


window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))
window.bind('<Return>', restart_game)


my_snake = Snake()
my_food = Food()

nextturn(my_snake, my_food)

window.mainloop()



