import pygame
from battlefield import Battlefield
from redraw_cards import RedrawCards
import json
from card_factory import Card
import random
class WarbornLoop:
    """Main instance to run the game"""

    def __init__(self):
        pygame.init()

        self.WIDTH, self.HEIGHT = 1280, 920
        self.screen = pygame.display.set_mode((0, 0))
        pygame.display.set_caption("Warborn")

        self.clock = pygame.time.Clock()
        self.battlefield = Battlefield(self)
        self.redraw_cards = RedrawCards(self)

    def run_game(self):
        """Runs the game"""

        background = pygame.image.load("assets/war.png").convert()
        background = pygame.transform.scale(
            background, (self.WIDTH, self.HEIGHT)
        )

        # Create card objects
        FILE = "test_rally.json"
        with open(file = f"data/{FILE}", mode= "r") as file:
            json_cards = json.load(file)
        
        self.all_cards = []
        for faction_name,faction_cards in json_cards.items():
            for card in faction_cards:
                card_object = Card(
                    card["name"],
                    card["power"],
                    card["hero"],
                    card["ability"],
                    card["description"],
                    card["image"],
                    card["row"],
                    )
                self.all_cards.append(card_object)
        
        player1_deck = self._create_deck()
        player1_hand = self._create_hand(player1_deck)
        player2_deck = self._create_deck()
        player2_hand = self._create_hand(player2_deck)
         
        turn_counter = True # true for player1 false for player2
        running = True
        player1_passed = False
        player2_passed = False
        self.redraw_card_screen = False
        self.battle_grid = {
            "player1":{"melee":[],"range":[],"siege":[]},
            "player2":{"melee":[],"range":[],"siege":[]}
        }
        
        
        
                            
                       
        while running:
            click_pos = None
            place_card_bool = None
            pass_clicked = None
            # Check for events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Click pos for redraw cards screen
                    if event.button == 1: 
                        click_pos = event.pos
                    
                    if turn_counter:
                        if event.button == 1: 
                            place_card_bool = True
                    
                    if event.button == 1:
                        pass_clicked = event.pos
            
            
                    
                    
                
                
                
    

            
                    
                
                
            self.screen.fill((0, 0, 0))
            if self.redraw_card_screen:
                self.redraw_cards.draw_rects()
                
                self.redraw_cards.redraw_card(click_pos,player1_hand)

                
                
                
            else:
                if player1_passed and player2_passed:
                    # Both players pass so check for winning score
                    pass
                elif player1_passed:
                    # Player 1 passed so switch to player 2
                    turn_counter = False
                elif player2_passed:
                    turn_counter = True
                
                
                
                # Background
                #self.screen.blit(background, (0, 0)) 
                self.battlefield.draw_battlefield()
                startx = 520
                starting_card_index = 0
                last_card_index = len(player1_hand)
                mouse_pos = pygame.mouse.get_pos()
                rects = []
                # Draw player1 cards
                a = 107
                b = 177
                total_width = len(player1_hand) * 110
                half_width = total_width / 2
                startx = self.battlefield.player_deck_rect.centerx - half_width
                
                for i, card in enumerate(player1_hand[starting_card_index:last_card_index]):
                    card_rect = pygame.Rect(startx,890,a,b)
                    #pygame.draw.rect(self.screen,"purple",card_rect)
                    image = pygame.image.load(card.image).convert_alpha()
                    image = pygame.transform.scale(
                        image, (a, b)
                    )
                    card_rect.center = self.battlefield.player_deck_rect.center
                    card_rect.x = startx + 110 * i
                    self.screen.blit(image,card_rect)
                    #startx += 130
                    rects.append(card_rect)
                    
                    
                
                placement = {"player1":{"melee":460,"range":600,"siege":740},"player2":{"melee":1,"range":1,"siege":1}}
                for player in self.battle_grid:
                    for row_type,row in self.battle_grid[player].items():    
                        # Place card on correct row
                        for index,card in enumerate(row):
                            x = 600 + (index * 100) # Uses index to calculte multiple cards on the same row
                            total_width = len(row) * 110
                            half_width = total_width / 2
                            if card.row == "melee":
                                if player == "player1":
                                    centre = self.battlefield.player1_meele_rect.center
                                    startx = self.battlefield.player1_meele_rect.centerx - half_width
                                else:
                                    centre = self.battlefield.player2_meele_rect.center
                                    startx = self.battlefield.player2_meele_rect.centerx - half_width
                                    
                            elif card.row == "range":
                                if player == "player1":
                                    centre = self.battlefield.player1_range_rect.center
                                    startx = self.battlefield.player1_range_rect.centerx - half_width
                                else:
                                    centre = self.battlefield.player2_range_rect.center
                                    startx = self.battlefield.player2_range_rect.centerx - half_width
                                
                            elif card.row == "siege":
                                if player == "player1":
                                    centre = self.battlefield.player1_siege_rect.center
                                    startx = self.battlefield.player1_siege_rect.centerx - half_width
                                else:
                                    centre = self.battlefield.player2_siege_rect.center
                                    startx = self.battlefield.player2_siege_rect.centerx - half_width
                                    
                                
                            size = (107,127)
                            image = pygame.image.load(card.image).convert_alpha()
                            image = pygame.transform.scale(
                                image, size
                            )  
                                                        
                            card_r = pygame.rect.Rect(x,placement[player][card.row],size[0],size[1])
                            card_r.center = centre
                            card_r.x = startx + 110 * index
                            self.screen.blit(image,card_r)
                        
                        # point_pos = (pos[0]+30,pos[1]+55)
                        # # Draw point circle
                        # pygame.draw.circle(self.screen,"blue",(point_pos[0],point_pos[1]),20)
                        # self.title_font = pygame.font.SysFont("arial", 46)
                        # title_text = self.title_font.render(f"{card.power}", True, (255, 255, 255))
                        # text_rect = title_text.get_rect(center=(point_pos[0],point_pos[1]))
                        # self.screen.blit(title_text, text_rect)
                
                if self.battlefield.pass_rect.collidepoint(mouse_pos[0],mouse_pos[1]):
                    if pass_clicked:
                        player1_passed = True
                        # Draw on screen to indicate passed
                        print("pass_clicked")
                
                        
                if turn_counter:
                    # Player1 turn
                    # Check for hover                           
                    mouse_pos = pygame.mouse.get_pos()
                    for rect in rects:
                        card = player1_hand[rects.index(rect)]
                        if rect.collidepoint(mouse_pos[0],mouse_pos[1]):
                            image = pygame.image.load(card.image).convert_alpha()
                            image = pygame.transform.scale(
                                image, (390, 400)
                            )
                            hover_rect = image.get_rect(topleft=(0, 255))
                            hover_rect.center = self.screen.get_rect().center
                            
                            pygame.draw.rect(self.screen,"green",hover_rect)
                            self.screen.blit(image,hover_rect)
                            
                            # Draw point circle
                            # pos = (570,480)
                            # pygame.draw.circle(self.screen,"blue",pos,35)
                            # self.title_font = pygame.font.SysFont("arial", 46)
                            # title_text = self.title_font.render(f"{card.power}", True, (255, 255, 255))
                            # text_rect = title_text.get_rect(center=pos)
                            # self.screen.blit(title_text, text_rect)
                            
                            break
                    
                    if player1_hand:
                        
                        # Places Card 
                        if place_card_bool and rect.collidepoint(mouse_pos[0],mouse_pos[1]):
                            self.battle_grid["player1"][card.row].append(card)
                            player1_hand.remove(card)
                            rects.remove(rect)
                            
                            # Check for ability
                            if card.ability:
                                if card.ability == "Rally":
                                    all_rally_cards = [i for i in self.battle_grid["player1"][card.row] if i.ability == "Rally"]
                                    for row_type,row in self.battle_grid["player1"].items():
                                        for c in row:         
                                            if c.name != card.name and c.row == card.row and c.ability != "Rally":                                  
                                                c.power += len(all_rally_cards)
                            
                            # Calculate row total                       
                            if card.row == "melee":
                                self.battlefield.player1_melee_point = sum([i.power for i in self.battle_grid["player1"][card.row]])
                            elif card.row == "range":
                                self.battlefield.player1_range_point = sum([i.power for i in self.battle_grid["player1"][card.row]])
                            else:
                                self.battlefield.player1_siege_point = sum([i.power for i in self.battle_grid["player1"][card.row]])

                
                            melee_total = sum(i.power for i in self.battle_grid["player1"]["melee"])
                            range_total = sum(i.power for i in self.battle_grid["player1"]["range"])
                            siege_total = sum(i.power for i in self.battle_grid["player1"]["siege"])
                            
                            self.battlefield.player1_total = melee_total + range_total + siege_total
                            
                            turn_counter = False
                    else:
                        print("No cards in player1 hand")
                                        
                elif not turn_counter:
                    # Player2 turn
                    # AI turn for now
                    if player2_hand:
                        
                        card = random.choice(player2_hand)
                        player2_hand.remove(card)
                        self.battle_grid["player2"][card.row].append(card)
                        turn_counter = True
                    else:
                        print("No cards in player2 hand")
                    
                    # Calculate row total
                    if card.row == "melee":
                        self.battlefield.player2_melee_point = sum([i.power for i in self.battle_grid["player2"][card.row]])
                    elif card.row == "range":
                        self.battlefield.player2_range_point = sum([i.power for i in self.battle_grid["player2"][card.row]])
                    else:
                        self.battlefield.player2_siege_point = sum([i.power for i in self.battle_grid["player2"][card.row]])
                    
                    # Calculate total points
                    melee_total = sum(i.power for i in self.battle_grid["player2"]["melee"])
                    range_total = sum(i.power for i in self.battle_grid["player2"]["range"])
                    siege_total = sum(i.power for i in self.battle_grid["player2"]["siege"])
                    
                    self.battlefield.player2_total = melee_total + range_total + siege_total
                
                
                # Calculate total points
                        
                
                # Update display
                    
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
    
    def _create_deck(self):
        """Creates a deck from the generated cards"""
        # Create Decks
        deck = []
        for _ in range(20):
            chosen_card = random.choice(self.all_cards)
            self.all_cards.remove(chosen_card)
            deck.append(chosen_card)
        return deck
    
    def _create_hand(self,deck):
        """Chooses 7 cards from deck"""
        deck = deck
        hand = []
        for _ in range(7):
            r_card = random.choice(deck)
            deck.remove(r_card)
            hand.append(r_card)
        return hand
    
    
            
        
        
    
    
    



main_instance = WarbornLoop()
main_instance.run_game()

# Things i want to do
# Make hover faster
# Have card when hover be image of more detailed with description
# Have card on board and shown in hand just image, power, skill, (hero cards will have special power icon to show) see demo