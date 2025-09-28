import pygame
import random
import os
import sys

# Initialize Pygame
pygame.init()
pygame.font.init()
pygame.mixer.init()

# Constants
WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60
BUTTON_COLOR = (50, 50, 50)
HOVER_COLOR = (100, 100, 100)
TEXT_COLOR = (255, 255, 255)
WIN_COLOR = (0, 255, 0)
LOSE_COLOR = (255, 0, 0)
DRAW_COLOR = (255, 255, 0)
BUTTON_WIDTH, BUTTON_HEIGHT = 200, 50

# Setup screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wild Clash - SWG Edition")

# Fonts
FONT_LARGE = pygame.font.SysFont('Arial', 36, bold=True)
FONT_MEDIUM = pygame.font.SysFont('Arial', 28)
FONT_SMALL = pygame.font.SysFont('Arial', 20)

# Load background image safely
def load_background():
    try:
        bg_path = os.path.join(os.path.dirname(__file__), 'bg.png')
        return pygame.image.load(bg_path)
    except Exception as e:
        print(f"Error loading background image: {e}")
        return None

background = load_background()

# Game choices
choices = ['snake', 'water', 'gun']

# Colors for choices
CHOICE_COLORS = {
    'snake': (0, 128, 0),  # Green
    'water': (0, 0, 255),  # Blue
    'gun': (128, 128, 128) # Gray
}

# High score file
HIGHSCORE_FILE = 'highscore.txt'

# Load high score
def load_highscore():
    try:
        with open(HIGHSCORE_FILE, 'r') as f:
            return int(f.read().strip())
    except:
        return 0

# Save high score
def save_highscore(score):
    with open(HIGHSCORE_FILE, 'w') as f:
        f.write(str(score))

highscore = load_highscore()

# Game states
MENU = 0
GAME = 1
GAME_OVER = 2
state = MENU

# Game variables
difficulty = 'medium'
rounds = 0
max_rounds = {'easy': 5, 'medium': 10, 'hard': 15}
player_score = 0
computer_score = 0
player_choice = None
computer_choice = None
result_text = ""
result_color = TEXT_COLOR
streak = 0
mouse_clicked = False
fade_alpha = 0
fade_start = False

# Sound functions
def play_sound(frequency, duration=200):
    try:
        pygame.mixer.Sound(pygame.sndarray.make_sound(
            pygame.sndarray.array(pygame.mixer.Sound(buffer=bytearray(44100 * duration // 1000 * 2)), 44100, 1)
        )).play()
    except:
        pass  # No sound if fails

# Game logic
def get_result(player, computer):
    if player == computer:
        return "Draw", DRAW_COLOR
    elif (player == 'snake' and computer == 'water') or \
         (player == 'water' and computer == 'gun') or \
         (player == 'gun' and computer == 'snake'):
        return "You Win", WIN_COLOR
    else:
        return "Computer Wins", LOSE_COLOR

# Draw text helper
def draw_text(text, x, y, color=TEXT_COLOR, font=FONT_MEDIUM, center=False):
    render = font.render(text, True, color)
    rect = render.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(render, rect)

# Draw choice icon (simple shape)
def draw_choice_icon(choice, x, y, size=50):
    color = CHOICE_COLORS[choice]
    if choice == 'snake':
        # Draw a simple snake (rectangle with head)
        pygame.draw.rect(screen, color, (x, y, size, size//2))
        pygame.draw.circle(screen, color, (x + size, y + size//4), size//4)
    elif choice == 'water':
        # Draw water (waves)
        for i in range(3):
            pygame.draw.arc(screen, color, (x + i*10, y, size//3, size), 0, 3.14, 3)
    elif choice == 'gun':
        # Draw gun (rectangle with barrel)
        pygame.draw.rect(screen, color, (x, y, size//2, size))
        pygame.draw.rect(screen, color, (x + size//2, y + size//4, size//2, size//2))

# Button helper
def draw_button(x, y, text, mouse_pressed, action=None, font=FONT_MEDIUM):
    mouse = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)

    if rect.collidepoint(mouse):
        pygame.draw.rect(screen, HOVER_COLOR, rect)
        if mouse_pressed and action:
            play_sound(800, 100)  # Click sound
            return action
    else:
        pygame.draw.rect(screen, BUTTON_COLOR, rect)

    draw_text(text, x + BUTTON_WIDTH // 2, y + BUTTON_HEIGHT // 2, center=True, font=font)
    return None

# Main loop
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BLACK)
    if background:
        screen.blit(pygame.transform.scale(background, (WIDTH, HEIGHT)), (0, 0))

    # Mouse click check
    mouse_pressed = False
    if pygame.mouse.get_pressed()[0]:
        if not mouse_clicked:
            mouse_pressed = True
            mouse_clicked = True
    else:
        mouse_clicked = False

    if state == MENU:
        draw_text("Wild Clash - SWG Edition", WIDTH//2, 100, font=FONT_LARGE, center=True)
        draw_text(f"High Score: {highscore}", WIDTH//2, 150, font=FONT_MEDIUM, center=True)
        draw_text("Select Difficulty:", WIDTH//2, 200, font=FONT_MEDIUM, center=True)

        result = draw_button(100, 250, "Easy (5 rounds)", mouse_pressed, "easy")
        if not result:
            result = draw_button(300, 250, "Medium (10 rounds)", mouse_pressed, "medium")
        if not result:
            result = draw_button(500, 250, "Hard (15 rounds)", mouse_pressed, "hard")

        if result:
            difficulty = result
            rounds = 0
            player_score = 0
            computer_score = 0
            streak = 0
            state = GAME

    elif state == GAME:
        draw_text(f"Difficulty: {difficulty.capitalize()}", 30, 30, font=FONT_SMALL)
        draw_text(f"Round: {rounds}/{max_rounds[difficulty]}", 30, 50, font=FONT_SMALL)
        draw_text(f"Score - You: {player_score} | Computer: {computer_score}", 30, 70, font=FONT_MEDIUM)
        draw_text(f"Streak: {streak}", 30, 100, font=FONT_SMALL)
        draw_text(f"High Score: {highscore}", 30, 120, font=FONT_SMALL)

        if result_text and fade_alpha < 255:
            fade_alpha += 10
        if result_text:
            fade_surface = pygame.Surface((WIDTH, 50))
            fade_surface.set_alpha(fade_alpha)
            fade_surface.fill(result_color)
            screen.blit(fade_surface, (0, 150))
            draw_text(result_text, WIDTH//2, 175, color=BLACK, center=True, font=FONT_MEDIUM)

        # Show choices if game not over
        if rounds < max_rounds[difficulty]:
            result = draw_button(100, 250, "🐍 Snake", mouse_pressed, "snake")
            if not result:
                result = draw_button(300, 250, "💧 Water", mouse_pressed, "water")
            if not result:
                result = draw_button(500, 250, "🔫 Gun", mouse_pressed, "gun")

            if result:
                player_choice = result
                computer_choice = random.choice(choices)
                outcome, color = get_result(player_choice, computer_choice)
                result_text = f"You: {player_choice.capitalize()} | Computer: {computer_choice.capitalize()} → {outcome}"
                result_color = color
                fade_alpha = 0
                fade_start = True
                rounds += 1

                if outcome == "You Win":
                    player_score += 1
                    streak += 1
                    play_sound(600, 300)  # Win sound
                elif outcome == "Computer Wins":
                    computer_score += 1
                    streak = 0
                    play_sound(300, 300)  # Lose sound
                else:
                    streak = 0
                    play_sound(400, 200)  # Draw sound

                if player_score > highscore:
                    highscore = player_score
                    save_highscore(highscore)
        else:
            state = GAME_OVER

    elif state == GAME_OVER:
        final = "Game Over! "
        if player_score > computer_score:
            final += "You Won!"
            color = WIN_COLOR
        elif player_score < computer_score:
            final += "Computer Won!"
            color = LOSE_COLOR
        else:
            final += "It's a Draw!"
            color = DRAW_COLOR
        draw_text(final, WIDTH//2, 200, color=color, font=FONT_LARGE, center=True)
        draw_text(f"Final Score: {player_score}", WIDTH//2, 250, font=FONT_MEDIUM, center=True)
        draw_text("Press R to Restart or ESC to Quit", WIDTH//2, 300, font=FONT_MEDIUM, center=True)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_r and state == GAME_OVER:
                state = MENU

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
