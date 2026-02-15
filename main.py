import pygame, sys
from button import Button
import random
from capy import *

pygame.init()

SCREEN = pygame.display.set_mode((800, 550))
pygame.display.set_caption("Main menu")
# Set the caption of the window
bg = pygame.image.load("sources/Background.png")
# Load the background image
def get_font(size):
    return pygame.font.Font("sources/font.ttf", size)
# getting the font from the file

def main_menu():
    while True:
        SCREEN.blit(bg, (0, 0))

        MENU_MOUSE_POS = pygame.mouse.get_pos()
#get the position of the mouse in menu window
        MENU_TEXT = get_font(45).render("MAIN MENU", True, "sienna2")
        MENU_RECT = MENU_TEXT.get_rect(center=(400, 150))
#add rectangles from the source pack, set the text and font that would be preset in it

        PLAY_BUTTON = Button(image=pygame.image.load("sources/Play Rect.png"), pos=(400, 250),
                             text_input="PLAY", font=get_font(25), base_color="sienna2", hovering_color="White")
        INSTR_BUTTON = Button(image=pygame.image.load("sources/Options Rect.png"), pos=(400, 350),
                              text_input="INSTRUCTIONS", font=get_font(25), base_color="sienna2",
                              hovering_color="White")
        QUIT_BUTTON = Button(image=pygame.image.load("sources/Quit Rect.png"), pos=(400, 450),
                             text_input="QUIT", font=get_font(25), base_color="sienna2", hovering_color="White")

        SCREEN.blit(MENU_TEXT, MENU_RECT)
        #update the screen

        for button in [PLAY_BUTTON, INSTR_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(SCREEN) #loooop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    run_game()
                if INSTR_BUTTON.checkForInput(MENU_MOUSE_POS):
                    instructions()
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit() #if some button is pressed (position), then for example play function is opened

        pygame.display.update()




def instructions():
    while True:
        INSTR_MOUSE_POS = pygame.mouse.get_pos()

        SCREEN.fill("purple")

        INSTR_TEXT1 = get_font(20).render("Tap on capybaras to get +20 points", True, "Black")
        INSTR_TEXT2 = get_font(20).render("Tapping on frogs gives -50 reduction,", True, "Black")
        INSTR_TEXT3 = get_font(20).render("You have 15 seconds to gain 300 poins", True, "Black")
        INSTR_TEXT4 = get_font(20).render("Good luck!", True, "Black")




        INSTR_RECT = INSTR_TEXT1.get_rect(center=(400, 80))
        SCREEN.blit(INSTR_TEXT1, INSTR_RECT)
        INSTR_RECT = INSTR_TEXT2.get_rect(center=(400, 160))
        SCREEN.blit(INSTR_TEXT2, INSTR_RECT)
        INSTR_RECT = INSTR_TEXT3.get_rect(center=(400, 240))
        SCREEN.blit(INSTR_TEXT3, INSTR_RECT)
        INSTR_RECT = INSTR_TEXT4.get_rect(center=(400, 320))
        SCREEN.blit(INSTR_TEXT4, INSTR_RECT)

        INSTR_BACK = Button(image=None, pos=(400, 450),
                              text_input="BACK", font=get_font(45), base_color="Black", hovering_color="Green")

        INSTR_BACK.changeColor(INSTR_MOUSE_POS)
        INSTR_BACK.update(SCREEN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if INSTR_BACK.checkForInput(INSTR_MOUSE_POS):
                    main_menu()

        pygame.display.update()




main_menu()