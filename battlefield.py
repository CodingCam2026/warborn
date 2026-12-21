# File for drawing the battlefield
import pygame

class Battlefield:
    """Class for drawing the battlefield"""
    def __init__(self,main_game):
        self.main_game = main_game
        self.screen = self.main_game.screen
        self.player1_melee_point = 0
        self.player1_range_point = 0
        self.player1_siege_point = 0
        self.player2_melee_point = 0
        self.player2_range_point = 0
        self.player2_siege_point = 0
        
        self.player1_total = 0
        self.player2_total = 0

    
    def _draw_row_rect(self,image_path,coords):
        """"""
        image = pygame.image.load(image_path).convert()
        image = pygame.transform.scale(
            image, (700, 100)
        )
        rect = pygame.Rect(coords[0],coords[1], 700, 125)
        pygame.draw.rect(self.screen,"red",rect)
        return rect
        #self.screen.blit(image, (player2_siege_rect.x, player2_siege_rect.y))
    
    def _draw_draw_and_discard_pile_rect(self,coords):
        """"""
        draw_pile_rect = pygame.Rect(coords[0],coords[1], 100, 140)
        pygame.draw.rect(self.screen, "red", draw_pile_rect)
    
    def _draw_banner_rect(self,coords):
        """"""
        leader_rect = pygame.Rect(coords[0],coords[1], 400, 100)
        #leader_rect.center = (player1_leader_rect.centerx, self.main_game.HEIGHT - player1_leader_rect.centery)
        pygame.draw.rect(self.screen, "red", leader_rect)
        return leader_rect
    
        
    def _draw_player_deck(self,coords):
        """"""
        player_deck = pygame.Rect(coords[0],coords[1], 900, 180)
        pygame.draw.rect(self.screen, "orange", player_deck)
        return player_deck
        
    def draw_battlefield(self):
        """"""
        # Middle rect
        self.middle_rect = pygame.Rect(0, 0, 700, 10)
        self.middle_rect.center = self.screen.get_rect().center
        self.middle_rect.y = 440
        pygame.draw.rect(self.screen, "orange", self.middle_rect)
        
        
        # Weather row
        self.weather_rect = pygame.Rect(20, 380, 400, 140)
        pygame.draw.rect(self.screen, "yellow", self.weather_rect)
                
        # Player 2 Side
        # Card rows
        x = 610
        self.player2_meele_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,20))
        self.player2_range_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,160))
        self.player2_siege_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,300))
        
        # # Draw Pile
        # self._draw_draw_and_discard_pile_rect((1170,15))
        
        # # Discard Pile
        # self._draw_draw_and_discard_pile_rect((1000,15))
        
        # # Draw Leader
        self.player2_banner = self._draw_banner_rect((20,250))
        
        # # Draw Banner
        # #self._draw_banner_rect((10,200))
        
        # # Player 1 Side
        # #self._draw_banner_rect((10,530))
        self.player1_meele_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,470))
        self.player1_range_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,610))
        self.player1_siege_rect = self._draw_row_rect("assets/board/player2_melee_row.png",(x,750))
        
        # # Draw Pile
        # self._draw_draw_and_discard_pile_rect((1170,670))
        
        # # Discard Pile
        # self._draw_draw_and_discard_pile_rect((1000,670))
        # # Draw Leader
        self.player1_banner = self._draw_banner_rect((20,550))
        
        # # Player deck
        self.player_deck_rect = self._draw_player_deck((520,890))
        
        # Draw point labels
        # Player 2
        self._draw_row_point(self.player2_melee_point,self.player2_meele_rect)
        self._draw_row_point(self.player2_range_point,self.player2_range_rect)
        self._draw_row_point(self.player2_siege_point,self.player2_siege_rect)
        
        # # Player 1
        self._draw_row_point(self.player1_melee_point,self.player1_meele_rect)
        self._draw_row_point(self.player1_range_point,self.player1_range_rect)
        self._draw_row_point(self.player1_siege_point,self.player1_siege_rect)
        
        # Total point
        self._draw_total_point(self.player1_total,self.player1_banner)
        self._draw_total_point(self.player2_total,self.player2_banner)
        
        self.pass_rect = self._draw_pass_rect()
        
    def _draw_row_point(self,value,row_rect):
        """Draws the row point"""
        pygame.draw.circle(self.screen,"blue",(560,row_rect.center[1]),40)
        self.title_font = pygame.font.SysFont("arial", 46)
        title_text = self.title_font.render(f"{value}", True, (255, 255, 255))
        text_rect = title_text.get_rect(center=(560,row_rect.center[1]))
        self.screen.blit(title_text, text_rect)
    
    def _draw_total_point(self,value,banner):
        """Draws the total point"""
        pygame.draw.circle(self.screen,"blue",(470,banner.center[1]),40)
        self.title_font = pygame.font.SysFont("arial", 46)
        title_text = self.title_font.render(f"{value}", True, (255, 255, 255))
        text_rect = title_text.get_rect(center=(470,banner.center[1]))
        self.screen.blit(title_text, text_rect)
    
    def _draw_pass_rect(self):
        """Draws the pass rect"""
        pass_rect = pygame.Rect(40,1000, 300, 50)
        pygame.draw.rect(self.screen, "orange", pass_rect)
        
        title_font = pygame.font.SysFont("arial", 46)
        title_text = title_font.render(f"PASS", True, (0, 0, 0))
        text_rect = title_text.get_rect(center=pass_rect.center)
        self.screen.blit(title_text, text_rect)
        return pass_rect