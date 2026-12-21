# File for making the cards
import pygame
class Card:
    """Class for making a card object"""
    def __init__(self,name,power,hero,ability,description,image,row):
        self.name = name
        self.power = power
        self.hero = hero
        self.ability = ability
        self.description = description
        self.image = image
        self.row = row
        
        # Create image
        self.image_obj = pygame.image.load(self.image).convert()
        self.image_obj = pygame.transform.scale(
            self.image_obj, (300, 300)
        )
    
    def draw_image(self,screen,image,coords):
        """"""
        screen.blit(image, (coords[0], coords[1]))

    
    