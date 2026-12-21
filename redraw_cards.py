import pygame
import random
# File for managing the Redraw card screen and Logic
class RedrawCards:
    """Class for managing the redrawing sytsem such logic and rect making"""
    def __init__(self,main_game):
        self.main_game = main_game
        self.screen = self.main_game.screen
        self.WIDTH = self.main_game.WIDTH
        
        self.start_card_index = 0
        self.last_card_index = 4
        self.redraw_counter = 0
        
        
        
        
    def draw_rects(self):
        """Draws the rects and layouts the scrcture """
        # Redraw Cards text
        self.title_font = pygame.font.SysFont("arial", 46)
        title_text = self.title_font.render("Redraw Cards", True, (255, 255, 255))
        self.screen.blit(title_text, (self.WIDTH/2 - 130, 20))
        
        # Subtitle Text
        self.subtitle_font = pygame.font.SysFont("arial", 30)
        subtitle_text = self.subtitle_font.render("Choose 2 cards to redraw", True, (255, 255, 255))
        self.screen.blit(subtitle_text, (self.WIDTH/2 - 150, 100))
        
        # Text counter amount
        
        
        # Screen for redrawing cards
        redraw_card_rect = pygame.Rect(0,0,1200,420)
        redraw_card_rect.center = self.screen.get_rect().center
        pygame.draw.rect(self.screen,"red",redraw_card_rect)
        
        # Acept Button
        self.acept_cards_button = pygame.Rect(0,0,300,100)
        self.acept_cards_button.center = (redraw_card_rect.centerx,redraw_card_rect.centery + 350)
        pygame.draw.rect(self.screen,"blue",self.acept_cards_button)
        
        # Left arrow 
        self.left_arrow_rect = pygame.Rect(10,10,20,420)
        self.left_arrow_rect.y = redraw_card_rect.y
        pygame.draw.rect(self.screen,"pink",self.left_arrow_rect)
        
        # Right arrow 
        self.right_arrow_rect = pygame.Rect(1250,10,20,420)
        self.right_arrow_rect.y = redraw_card_rect.y
        pygame.draw.rect(self.screen,"pink",self.right_arrow_rect)
    
    
    
    
    def redraw_card(self,click_pos, player1_deck):
        """"""
        self.all_cards = self.main_game.all_cards
        startingx = 45
        power_text_startingx = 110
        for card in player1_deck[self.start_card_index:self.last_card_index]:

            # Draw card image
            
            image = pygame.image.load(card.image).convert_alpha()
            image = pygame.transform.scale(image, (290, 410))

            # Rectangle matches displayed image
            rect = image.get_rect(topleft=(startingx, 255))
            
            
            # Check for clicks
            if click_pos is not None:
                if rect.collidepoint(click_pos) and self.redraw_counter < 2:
                    print("-------------")
                    print("Chosen card",card.name)
                    print("-------------")
                    
                    # Redraw card logic
                    self.redraw_counter += 1
                    redraw_card_index = player1_deck.index(card)
                    
                    player1_deck.remove(card)
                    rc = random.choice(self.all_cards)
                    self.all_cards.remove(rc)
                    print("---------")
                    print("New card",rc.name)
                    print("---------")
                    player1_deck.insert(redraw_card_index,rc)
                    
                if self.redraw_counter == 2:
                    self.main_game.redraw_card_screen = False
            

            # Draw image
            self.screen.blit(image, rect)

            
            # Draw power text
            power_text = self.subtitle_font.render(
                str(card.power),
                True,
                (255, 255, 255)
            )

            power_text_rect = power_text.get_rect(
                center=(power_text_startingx + 25, 485)
            )

            self.screen.blit(power_text, power_text_rect)

            startingx += 300
            power_text_startingx += 300
        
        
        # update screen
        counter_text = self.title_font.render(f"{self.redraw_counter}/2", True, (255, 255, 255))
        self.screen.blit(counter_text, (self.WIDTH/2 - 30, 140))
        
        ##########
        if click_pos is not None:

            if self.acept_cards_button.collidepoint(click_pos):
                redraw_card_screen = False

            elif self.right_arrow_rect.collidepoint(click_pos):
                if self.last_card_index < len(player1_deck):
                    self.start_card_index += 1
                    self.last_card_index += 1

            elif self.left_arrow_rect.collidepoint(click_pos):
                if self.start_card_index > 0:
                    self.start_card_index -= 1
                    self.last_card_index -= 1