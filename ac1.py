import math 
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X=350
PLAYER_START_Y=360
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX=150
ENEMY_SPEED_Y=40
ENEMY_SPEED_X=4
COLLISION_DISTANCE = 27

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

background = pygame.image.lload('background.png')
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerImg = pygame.image.load('player.png')
playerX = PLAYER_START_X
playerY =PLAYER_START_Y
playerX_CHANGE = 0

enemyImg = []
enemyX=[]
enemyY = []
enemyX_change=[]
enemyY_change=[]
num_of_enemies = 6
for _i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0,SCREEN_WIDTH - 64))
    enemyY.append(random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

bulletImg = pygame.image.load('nullet.png')
bulletX =0
bullet = PLAYER_START_Y
bullet_chage = 0
bullet = "ready"

score_value = 0
font = pygame.font.Font('freesansbold.ttf' , 32)
textX = 10
textY = 10
over_font = pygame.font.Font('freesansbold.ttf' , 64)
def show_score(x,y):
    score = font.render("Score : " + str(score_value), True , (255,255,255))
    screen.blit(score, (x,y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255,255,255))
    screen.blit(over_text, (200,250))
def player(x,y):
    screen.blit(playerImg, (x,y))
def enemy(x,y,i):
    screen.blit(enemyImg[i], (x,i))

def fire_bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y+10))
def isCollision(enemyX,enemyY,bulletX,bulletY):
    distance = math.sqrt((enemyX - bulletY)**2+(enemyY-bulletY)**2)
    return distance <COLLISION_DISTANCE