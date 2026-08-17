import random
import time
import pygame



class Main:
    def __init__(self):
        # Initialize Pygame and set up the game window
        pygame.init()               
        pygame.display.set_caption("Snake Game")
        self.window_x = 720
        self.window_y = 480
        self.game_window = pygame.display.set_mode((self.window_x, self.window_y))
        self.block_size = 30


        self.fps = pygame.time.Clock() #putting the clock to control the speed of the snake and call it fps cuz it looks cool

        #setting up the colors for the game
        self.black = pygame.Color(0, 0, 0) 
        self.white = pygame.Color(255, 255, 255)
        self.blue = pygame.Color(0, 0, 255)
        self.red = pygame.Color(255, 0, 0)
        self.green = pygame.Color(0, 255, 0)
        self.dark_green = pygame.Color(0, 128, 0)

        #snake attributes
        self.snake_speed = 10
        self.snake_body = [[90, 60], [60, 60], [30, 60]]

        #fruit attributes
        self.fruit_position = [
            random.randrange(1, (self.window_x//self.block_size)) * self.block_size,
            random.randrange(1, (self.window_y//self.block_size)) * self.block_size
            ]
        self.fruit_spawn = True

        #game status
        self.running = True
        self.direction = 'RIGHT'
        self.direction_change = self.direction

        #score management
        self.score = 0
        self.high_score = 0

        self.load_high_score()

    def show_score(self, color, font="Arial", size=20):
        score_font = pygame.font.SysFont(font, size) # creates the font object with the specified font and size
        score_surface = score_font.render('Score : ' + str(self.score), True, color) # creates a surface with the rendered text
        score_rect = score_surface.get_rect() # gets the rectangle enclosing the text
        score_rect.topleft = (10, 10) #specifying the location of the rectangle
        self.game_window.blit(score_surface, score_rect) #inserts the text surface onto the game window

    def game_over(self):
        my_font= pygame.font.SysFont('Arial', 50)
        game_over_surafce = my_font.render('GAME OVER', True, self.red)
        self.game_over_rect = game_over_surafce.get_rect()
        self.game_over_rect.midtop = (self.window_x/2, self.window_y/4)
        self.game_window.blit(game_over_surafce, self.game_over_rect)

        self.save_high_score()
        pygame.display.flip() # updates the display to pause the game and show the game over message
        time.sleep(2) # pauses the game for 2 seconds
        pygame.quit() # quits the game

    def show_high_score(self, color, font="Arial", size=20):
        high_score_font= pygame.font.SysFont(font, size)
        high_score_surface = high_score_font.render('High Score : ' + str(self.high_score), True, color)
        high_score_rect = high_score_surface.get_rect()
        high_score_rect.topright = (self.window_x - 10, 10)
        self.game_window.blit(high_score_surface, high_score_rect)

    def load_high_score(self):
        try:
            with open("high_score.txt", "r") as file: #opens the high score file in read
                self.high_score = int(file.read())
        except FileNotFoundError:
            self.high_score = 0

    def save_high_score(self):
        if self.score > self.high_score: #checks the score is higher than the high score
            self.high_score = self.score
            with open("high_score.txt", "w") as file: #saves the new high score
                file.write(str(self.high_score))


    def input_management(self):
        #it assigns the function of the keys
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == ord('w'):
                    self.direction_change = 'UP'
                elif event.key == pygame.K_DOWN or event.key == ord('s'):
                    self.direction_change = 'DOWN'
                elif event.key == pygame.K_LEFT or event.key == ord('a'):
                    self.direction_change = 'LEFT'
                elif event.key == pygame.K_RIGHT or event.key == ord('d'):
                    self.direction_change = 'RIGHT'
                elif event.key == pygame.K_ESCAPE or event.key == pygame.K_END:
                    self.running = False


    def update_direction(self):
        #updates the direction of the snake based on the input, ensuring that it cannot reverse direction directly
        if self.direction_change == 'UP' and not self.direction == 'DOWN':
            self.direction = 'UP'
        elif self.direction_change == 'DOWN' and not self.direction == 'UP':
            self.direction = 'DOWN'
        elif self.direction_change == 'LEFT' and not self.direction == 'RIGHT':
            self.direction = 'LEFT'
        elif self.direction_change == 'RIGHT' and not self.direction == 'LEFT':
            self.direction = 'RIGHT'

    def snake_movement(self):
        #updates the position of the snake based on its current direction and checks for fruit consumption

        new_head = list(self.snake_body[0]) #creates a list of new head of snake

        if self.direction == 'UP':
            new_head[1] -= self.block_size
        elif self.direction == 'DOWN':
            new_head[1] += self.block_size
        elif self.direction == 'LEFT':
            new_head[0] -= self.block_size   
        elif self.direction == 'RIGHT':
            new_head[0] += self.block_size

        self.snake_body.insert(0, new_head) #inserts of the new head

        if new_head == self.fruit_position: #checks if the snake has eaten the fruit
            self.score += 10
            self.snake_speed += 0.1
            self.fruit_spawn = False # triggers the spawning of a new fruit

        else:
            self.snake_body.pop() #removes the last segment if the snake has not eaten the fruit, keeping the snake's length constant

    def fruit_spawn_run(self):
        if not self.fruit_spawn:
            self.fruit_position = [
                random.randrange(1, (self.window_x//self.block_size)) * self.block_size,
                random.randrange(1, (self.window_y//self.block_size)) * self.block_size
                ] # summons a new fruit position if no fruit is present on the screen

            
            while self.fruit_position in self.snake_body: # ensures that the new fruit position does not overlap with the snake's body
                self.fruit_position = [
                    random.randrange(1, (self.window_x//self.block_size)) * self.block_size,
                    random.randrange(1, (self.window_y//self.block_size)) * self.block_size
                    ]

        self.fruit_spawn = True # stops the fruit from spawning again until the snake eats it

    def draw(self):
        #draws the game elements on the screen, including the snake and the fruit

        self.game_window.fill(self.black)

        for i in self.snake_body:   #creates snake segments
            pygame.draw.rect(self.game_window, self.green, pygame.Rect(i[0], i[1], self.block_size, self.block_size))

        pygame.draw.rect(self.game_window, self.dark_green, pygame.Rect(self.snake_body[0][0], self.snake_body[0][1], self.block_size, self.block_size)) #create snake head

        pygame.draw.rect(self.game_window, self.blue, pygame.Rect(self.fruit_position[0], self.fruit_position[1], self.block_size, self.block_size)) #create fruit


    def check_collision(self):
        # checks for collision on walls and self-collision

        #wall collision
        if self.snake_body[0][0] < 0:
            self.snake_body[0][0] = self.window_x - self.block_size
        elif self.snake_body[0][0] >= self.window_x:
            self.snake_body[0][0] = 0 # Warps the snake to the opposite side of the screen when it collides with the wall along the x-axis

        if self.snake_body[0][1] < 0:
            self.snake_body[0][1] = self.window_y - self.block_size
        elif self.snake_body[0][1] >= self.window_y:
            self.snake_body[0][1] = 0 # Warps the snake to the opposite side of the screen when it collides with the wall along the y-axis

        #self-collision
        if self.snake_body[0][1] < 0 or self.snake_body[0][1] > self.window_y-self.block_size:
            return True
        for block in self.snake_body[1:]:
            if self.snake_body[0]== block:
                return True
        return False

        


    def start(self):
        #starts the main game
        while self.running:
            self.input_management()
            self.update_direction()
            self.snake_movement()
            self.fruit_spawn_run()
            if self.check_collision():
                self.game_over()
            self.draw()
            self.show_score(self.blue)
            self.show_high_score(self.red)

            
            pygame.display.update() #updates the display to show the new frame
            self.fps.tick(self.snake_speed) #loads the next frame based on the snake's speed, controlling the game's frame rate

            
        self.save_high_score() # save the high score when the game ends
        pygame.quit()


#Create the main loop
if __name__ == "__main__":
    App = Main()
    App.start()
        


'''
Possible Improvements:
1. Add a red fruit that gives more points when eaten but is less common and disappears  after a short time.
2. Add a pause feature that allows the player to pause and resume the game.
3. Make a better design of snake and fruit.
'''



