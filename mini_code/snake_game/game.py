import pygame
import sys
import random

# Game Variables
width = 800
height = 600
block_size = 20
speed = 10

# Colors
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((width, height))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        self.snake = [(200, 200), (220, 200), (240, 200)]
        self.direction = 'right'
        self.food = self.new_food()

    def new_food(self):
        return (random.randint(0, width - block_size) // block_size * block_size,
                random.randint(0, height - block_size) // block_size * block_size)

    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction != 'down':
                    self.direction = 'up'
                elif event.key == pygame.K_DOWN and self.direction != 'up':
                    self.direction = 'down'
                elif event.key == pygame.K_LEFT and self.direction != 'right':
                    self.direction = 'left'
                elif event.key == pygame.K_RIGHT and self.direction != 'left':
                    self.direction = 'right'

        head = self.snake[-1]
        if self.direction == 'up':
            new_head = (head[0], head[1] - block_size)
        elif self.direction == 'down':
            new_head = (head[0], head[1] + block_size)
        elif self.direction == 'left':
            new_head = (head[0] - block_size, head[1])
        elif self.direction == 'right':
            new_head = (head[0] + block_size, head[1])

        self.snake.append(new_head)
        if self.snake[-1] == self.food:
            self.food = self.new_food()
        else:
            self.snake.pop(0)

        if (self.snake[-1][0] < 0 or self.snake[-1][0] >= width or
            self.snake[-1][1] < 0 or self.snake[-1][1] >= height or
            self.snake[-1] in self.snake[:-1]):
            print('Game Over!')
            pygame.quit()
            sys.exit()

    def draw(self):
        self.display.fill(black)
        for pos in self.snake:
            pygame.draw.rect(self.display, white, (pos[0], pos[1], block_size, block_size))
        pygame.draw.rect(self.display, red, (self.food[0], self.food[1], block_size, block_size))
        pygame.display.flip()

    def run(self):
        while True:
            self.update()
            self.draw()
            self.clock.tick(speed)

if __name__ == "__main__":
    game = SnakeGame()
    game.run()