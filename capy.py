import pygame
import random
import sys
import os




def get_font(size):
    return pygame.font.Font("sources/font.ttf", size)


def run_game():
    # Initialize Pygame
    pygame.init()

    # Set up the screen
    WIDTH, HEIGHT = 800, 550
    SURFACE = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Whack-a-Capy")

    # Load capy, frog images, and sounds
    CAPY_IMAGE = pygame.image.load("capy.png").convert_alpha()
    FROG_IMAGE = pygame.image.load("frog.png").convert_alpha()
    SUCCESS_SOUND = pygame.mixer.Sound("success_sound.wav")
    SAD_SOUND = pygame.mixer.Sound("sad_sound.wav")
    CAPY_SONG = pygame.mixer.Sound("capybara_song.wav")
    CAPY_SONG.play(loops=-1)


    # Constants
    SPRITE_SIZE = 80
    SPRITE_SPEED = 3
    FPS = 60

    # Timer Constants
    START_TIME = 15  # seconds
    timer_text = get_font(23).render("", True, (0, 0, 0))
    timer_rect = timer_text.get_rect(topleft=(10,50))
    timer_end_time = pygame.time.get_ticks() + START_TIME * 1000  # Convert seconds to milliseconds

    class Sprite(pygame.sprite.Sprite):
        def __init__(self, image):
            super().__init__()
            self.image = pygame.transform.scale(image, (SPRITE_SIZE, SPRITE_SIZE))
            self.rect = self.image.get_rect()
            self.rect.x = random.randint(0, WIDTH - SPRITE_SIZE)
            self.rect.y = random.randint(-SPRITE_SIZE, 0)
            self.speed = SPRITE_SPEED

        def update(self):
            self.rect.y += self.speed
            if self.rect.top > HEIGHT:
                self.rect.x = random.randint(0, WIDTH - SPRITE_SIZE)
                self.rect.y = random.randint(-SPRITE_SIZE, 0)

    # Create sprites groups
    all_sprites = pygame.sprite.Group()
    capys = pygame.sprite.Group()
    frogs = pygame.sprite.Group()

    # Create capys
    for _ in range(10):
        capy = Sprite(CAPY_IMAGE)
        all_sprites.add(capy)
        capys.add(capy)

    # Create frogs
    for _ in range(5):
        frog = Sprite(FROG_IMAGE)
        all_sprites.add(frog)
        frogs.add(frog)

    # Set up the game loop
    clock = pygame.time.Clock()
    score = 0

    running = True
    game_over = False
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                # Get mouse position
                pos = pygame.mouse.get_pos()
                # Check if a capy or frog is clicked
                for sprite in all_sprites:
                    if sprite.rect.collidepoint(pos):
                        # If it's a capy, increase score, if it's a frog, decrease score
                        if sprite in capys:
                            sprite.rect.x = random.randint(0, WIDTH - SPRITE_SIZE)
                            sprite.rect.y = random.randint(-SPRITE_SIZE, 0)
                            score += 20
                            # Play the success sound
                            SUCCESS_SOUND.play()
                        elif sprite in frogs:
                            sprite.rect.x = random.randint(0, WIDTH - SPRITE_SIZE)
                            sprite.rect.y = random.randint(-SPRITE_SIZE, 0)
                            score -= 50
                            # Play the sad sound
                            SAD_SOUND.play()

        # Update all sprites
        if not game_over:
            all_sprites.update()

            # Check timer
            time_left = max(0, (timer_end_time - pygame.time.get_ticks()) // 1000)
            timer_text = get_font(26).render(f"Time: {time_left}", True, (0, 0, 0))
            if time_left == 0:
                game_over = True

        # Draw everything
        SURFACE.fill((154, 234, 255))
        all_sprites.draw(SURFACE)


        # Display score
        score_text = get_font(26).render(f"Your score: {score}", True, "Black")
        SURFACE.blit(score_text, (7, 15))  # show the score

        # Display timer
        SURFACE.blit(timer_text, timer_rect)



        if game_over:
            result = "WON" if score >= 300 else "LOST"
            result_text = get_font(29).render(f"GAME OVER - YOU {result}", True, ("Orange"))
            endgame = pygame.Surface((800, 550))
            endgame.fill("Purple")
            result_rect = result_text.get_rect(center=(endgame.get_width() // 2, endgame.get_height() - 400))
            endgame.blit(result_text, result_rect)


            #SURFACE.blit(endgame, ((WIDTH - endgame.get_width()) // 2, (HEIGHT - endgame.get_height()) // 2))

            # Add a button

            button_text = get_font(30).render("play again", True, ("Purple"))
            button_rect = button_text.get_rect(center=(endgame.get_width() // 2, endgame.get_height() - 100))
            pygame.draw.rect(endgame, ("Orange"), button_rect.inflate(20, 10))
            endgame.blit(button_text, button_rect.topleft)

            # Blit result surface onto the main screen
            SURFACE.blit(endgame,
                        ((WIDTH - endgame.get_width()) // 2, (HEIGHT - endgame.get_height()) // 2))


            # Check if button clicked
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    CAPY_SONG.stop()
                    os.system("python main.py")  # Run main.py to go back to the main menu

                    pygame.quit()
                    sys.exit()


        # Update the display
        pygame.display.flip()

        # Cap the frame rate
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    run_game()




