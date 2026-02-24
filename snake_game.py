"""
SNAKE GAME - Complete Working Version
Copy and paste this entire code into a single file and run it.
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GREEN = (0, 150, 0)
BLUE = (0, 100, 255)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        # Start with 3 segments in the middle
        middle_x = GRID_WIDTH // 2
        middle_y = GRID_HEIGHT // 2
        self.positions = [(middle_x, middle_y), 
                         (middle_x-1, middle_y), 
                         (middle_x-2, middle_y)]
        self.direction = RIGHT
        self.grow_flag = False
        
    def move(self):
        head = self.positions[0]
        dx, dy = self.direction
        new_head = (head[0] + dx, head[1] + dy)
        
        # Insert new head
        self.positions.insert(0, new_head)
        
        # Remove tail if not growing
        if not self.grow_flag:
            self.positions.pop()
        else:
            self.grow_flag = False
    
    def grow(self):
        self.grow_flag = True
    
    def check_collision(self):
        head = self.positions[0]
        
        # Check wall collision
        if (head[0] < 0 or head[0] >= GRID_WIDTH or 
            head[1] < 0 or head[1] >= GRID_HEIGHT):
            return True
        
        # Check self collision
        if head in self.positions[1:]:
            return True
        
        return False
    
    def draw(self, surface):
        for i, pos in enumerate(self.positions):
            x = pos[0] * GRID_SIZE
            y = pos[1] * GRID_SIZE
            rect = pygame.Rect(x, y, GRID_SIZE-2, GRID_SIZE-2)
            
            if i == 0:  # Head
                pygame.draw.rect(surface, GREEN, rect)
                # Draw eyes
                eye_size = 3
                if self.direction == RIGHT:
                    pygame.draw.circle(surface, BLACK, (x+15, y+5), eye_size)
                    pygame.draw.circle(surface, BLACK, (x+15, y+15), eye_size)
                elif self.direction == LEFT:
                    pygame.draw.circle(surface, BLACK, (x+5, y+5), eye_size)
                    pygame.draw.circle(surface, BLACK, (x+5, y+15), eye_size)
                elif self.direction == UP:
                    pygame.draw.circle(surface, BLACK, (x+5, y+5), eye_size)
                    pygame.draw.circle(surface, BLACK, (x+15, y+5), eye_size)
                elif self.direction == DOWN:
                    pygame.draw.circle(surface, BLACK, (x+5, y+15), eye_size)
                    pygame.draw.circle(surface, BLACK, (x+15, y+15), eye_size)
            else:  # Body
                pygame.draw.rect(surface, DARK_GREEN, rect)

class Food:
    def __init__(self, snake_positions):
        self.position = (0, 0)
        self.randomize_position(snake_positions)
    
    def randomize_position(self, snake_positions):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            self.position = (x, y)
            # Make sure food doesn't spawn on snake
            if self.position not in snake_positions:
                break
    
    def draw(self, surface):
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        rect = pygame.Rect(x, y, GRID_SIZE-2, GRID_SIZE-2)
        pygame.draw.rect(surface, RED, rect)
        # Add a little shine effect
        pygame.draw.circle(surface, WHITE, (x+5, y+5), 3)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.reset_game()
    
    def reset_game(self):
        self.snake = Snake()
        self.food = Food(self.snake.positions)
        self.score = 0
        self.game_over = False
        self.paused = False
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        return False
                
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                
                elif not self.paused:
                    if event.key == pygame.K_UP and self.snake.direction != DOWN:
                        self.snake.direction = UP
                    elif event.key == pygame.K_DOWN and self.snake.direction != UP:
                        self.snake.direction = DOWN
                    elif event.key == pygame.K_LEFT and self.snake.direction != RIGHT:
                        self.snake.direction = LEFT
                    elif event.key == pygame.K_RIGHT and self.snake.direction != LEFT:
                        self.snake.direction = RIGHT
        
        return True
    
    def update(self):
        if self.game_over or self.paused:
            return
        
        self.snake.move()
        
        # Check collisions
        if self.snake.check_collision():
            self.game_over = True
            return
        
        # Check food collision
        if self.snake.positions[0] == self.food.position:
            self.snake.grow()
            self.score += 10
            self.food = Food(self.snake.positions)  # Create new food
    
    def draw_grid(self):
        # Draw a subtle grid
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, (40, 40, 40), (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, (40, 40, 40), (0, y), (WINDOW_WIDTH, y))
    
    def draw(self):
        # Clear screen
        self.screen.fill(BLACK)
        
        if not self.game_over:
            # Draw grid
            self.draw_grid()
            
            # Draw game objects
            self.snake.draw(self.screen)
            self.food.draw(self.screen)
            
            # Draw score
            score_text = self.font.render(f'Score: {self.score}', True, WHITE)
            self.screen.blit(score_text, (10, 10))
            
            # Draw pause indicator
            if self.paused:
                pause_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
                pause_surface.set_alpha(128)
                pause_surface.fill((50, 50, 50))
                self.screen.blit(pause_surface, (0, 0))
                
                pause_text = self.font.render('PAUSED', True, WHITE)
                text_rect = pause_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
                self.screen.blit(pause_text, text_rect)
                
                continue_text = self.small_font.render('Press P to continue', True, WHITE)
                continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 40))
                self.screen.blit(continue_text, continue_rect)
        else:
            # Game over screen
            game_over_text = self.font.render('GAME OVER', True, RED)
            score_text = self.font.render(f'Final Score: {self.score}', True, WHITE)
            restart_text = self.small_font.render('Press SPACE to play again or ESC to quit', True, WHITE)
            
            game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 60))
            score_rect = score_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 20))
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 20))
            
            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    """Main function to start the game"""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"An error occurred: {e}")
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()