
import pygame
from source import tools
from source.states import intro

def main():    
    game = tools.Game()
    state = intro.Intro()
    game.run(state)
if __name__ == '__main__':
    main()