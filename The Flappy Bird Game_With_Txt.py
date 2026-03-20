#[Modules]******************************************
import pygame
import os
import time
import pygame.font
from pygame import sysfont
pygame.font.init()
#[Pre-Defined Functions]******************************************
def loading_image(path,dimentions):
    path = os.getcwd().replace("\\","/")+"/Resources/"+path
    image=pygame.image.load(path)
    object_of_image=pygame.transform.scale(image,dimentions)
    return object_of_image
#[Pre-Defined Variables]******************************************
Width, Height = 600, 500
location_of_bird = [0,Height//2]
location_of_background = [0,0]
game_window = pygame.display.set_mode((Width, Height))
countdown = False
Show_controls = True
backgrount_runoff = 0
font_style = pygame.font.SysFont('comicsans',40)
#Important variables****************************************
speed_of_the_game = 2
score = 0
#[Colour Variables]******************************************
White=(255,255,255)
Black=(0,0,0)
Red=(225,0,0)
Blue=(0,0,225)
Green=(112,225,0)
Yellow=(255,255,0)
#[User-Defined Events]******************************************
Game_is_over = pygame.USEREVENT +1
#[Game Objects]******************************************
Blue_bird = loading_image("bird_blue.png",(100,100))
Blue_bird_text = [font_style.render("Blue Bird",1,Blue),font_style.render("Press (2)",1,Blue)]
Red_bird = loading_image("bird_red.png",(100,100))
Red_bird_text = [font_style.render("Red Bird",1,Red),font_style.render("Press (1)",1,Red)]
Green_bird = loading_image("bird_green.png",(100,100))
Green_bird_text = [font_style.render("Green Bird",1,Green),font_style.render("Press (3)",1,Green)]
Background = loading_image("Forest_background.jpeg",(2000,Height))
Heading_text = font_style.render("CHOOSE YOUR BIRD:",1,Black)
bird = Blue_bird
bird_rectangle = pygame.Rect(location_of_bird[0],location_of_bird[1],100,100)
#[Post-Defined Functions]******************************************
def Titling():
    titletext = "Bhavya Sharma class 8th F DPSR"
    pygame.display.set_caption(titletext)
def updating_screen():
    pygame.display.update()
def display_window():
    global backgrount_runoff
    global score
    game_window.fill(White)
    bird_control()
    location_of_background[0]-= speed_of_the_game
    backgrount_runoff+= speed_of_the_game
    if Background.get_width()<backgrount_runoff+speed_of_the_game+Width:
        location_of_background[0]=0
        backgrount_runoff=0
    game_window.blit(Background,location_of_background)
    game_window.blit(bird,location_of_bird)
    score_text = font_style.render("Score: "+str(score),1,Yellow)
    game_window.blit(list_of_objects[number_of_object].image,(location_of_obasticals[0],list_of_objects[number_of_object].Height))
    game_window.blit(score_text,(Width-score_text.get_width(),0))
    if not countdown:
        font_style_for_cont = pygame.font.SysFont('comicsans',50)
        controles_text = [font_style_for_cont.render("Press SPACE, UP or DOWN Key",1,White),font_style_for_cont.render("To Play",1,White)]
        game_window.blit(controles_text[0],(30,400))
        game_window.blit(controles_text[1],(250,450))
def choosing_bird():
    global bird
    times_this_pro_ran = 0
    while True:
        controlling_the_speed_of_the_Frames_of_refreshing_the_screen()
        game_window.fill(White)
        game_window.blit(Red_bird_text[0],(30,100))
        game_window.blit(Red_bird_text[1],(30,130))
        game_window.blit(Red_bird,(30,200))
        game_window.blit(Blue_bird_text[0],(230,100))
        game_window.blit(Blue_bird_text[1],(230,130))
        game_window.blit(Blue_bird,(230,200))
        game_window.blit(Green_bird_text[0],(430,100))
        game_window.blit(Green_bird_text[1],(430,130))
        game_window.blit(Green_bird,(430,200))
        game_window.blit(Heading_text,((Width-Heading_text.get_width())//2,20))
        updating_screen()
        times_this_pro_ran+=1
        choise = key_check_for_bird_choosing()
        if choise == "RED":
            bird = Red_bird
            break
        if choise == "BLUE":
            bird = Blue_bird
            break
        if choise == "GREEN":
            bird = Green_bird
            break
        if choise == "exit":
            break
def key_check_for_bird_choosing():
    for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "RED"
                if event.key == pygame.K_2:
                    return "BLUE"
                if event.key == pygame.K_3:
                    return "GREEN"
            if event.type == pygame.QUIT:
                pygame.event.post(pygame.event.Event(Game_is_over))
                return "exit"
def controlling_the_speed_of_the_Frames_of_refreshing_the_screen():
    Frams_per_sec = 60
    clock=pygame.time.Clock()
    clock.tick(Frams_per_sec)
def bird_control():
    global countdown
    global location_of_bird
    Key_pressed = pygame.key.get_pressed()
    if (Key_pressed[pygame.K_SPACE] or Key_pressed[pygame.K_UP]) and location_of_bird[1]-5>0:
        location_of_bird[1]-=speed_of_the_game + 4
        bird_rectangle.y-=speed_of_the_game + 4
        pygame.draw.rect(game_window,Black,bird_rectangle)
        countdown = True
    if Key_pressed[pygame.K_DOWN] and location_of_bird[1]<Height-bird.get_height():
        location_of_bird[1]+=speed_of_the_game + 4
        bird_rectangle.y+=speed_of_the_game + 4
        countdown = True
    if countdown == True:
        location_of_bird[1]+=speed_of_the_game
        bird_rectangle.y+=speed_of_the_game
    if location_of_bird[1]>Height:
        pygame.event.post(pygame.event.Event(Game_is_over))
def deafeted():
    end_text = font_style.render("YOU LOST BIRD !!!",1,Black)
    game_window.fill(White)
    game_window.blit(bird,(Width//2-(bird.get_width()//2),Height//2-150))
    game_window.blit(end_text,(Width//2-(end_text.get_width()//2),Height//2))
    score_text = font_style.render("Score: "+str(score),1,Black)
    game_window.blit(score_text,(Width//2-(score_text.get_width()//2),Height//2+50))
    updating_screen()
    time.sleep(4)
#[Game Obsticales Variables]******************************************
location_of_obasticals = [-100,-10]
first_time = True
number_of_object = 0
#[Game Obsticales]******************************************
class Obsticales_1:
    #<class '__main__.Obsticales_1'>
    global location_of_obasticals
    def __init__(self,name,dimentions,Height):
        self.image = loading_image(name,dimentions)
        self.Height = Height
        self.rectangle = [pygame.Rect(location_of_obasticals[0],self.Height,self.image.get_width(),self.image.get_height())]
class Obsticales_2:
    #<class '__main__.Obsticales_2'>
    def __init__(self,name,dimentions,Height,from_above_to_space,from_space_to_below):
        self.image = loading_image(name,dimentions)
        self.Height = Height
        self.rectangle = [pygame.Rect(location_of_obasticals[0],self.Height,self.image.get_width(),from_above_to_space),pygame.Rect(location_of_obasticals[0],from_space_to_below,self.image.get_width(),Width-from_space_to_below)]
list_of_objects = []
ob1 = Obsticales_1("Obasticals (1).png",(60,Height//2),(Height//2))
list_of_objects.append(ob1)
ob7 = Obsticales_2("Obasticals (7).png",(90,Height+20),(-10),240,420)
list_of_objects.append(ob7)
ob4 = Obsticales_1("Obasticals (4).png",(200,200),(Height//2))
list_of_objects.append(ob4)
ob3 = Obsticales_2("Obasticals (3).png",(90,Height+20),(-10),165,350)
list_of_objects.append(ob3)
ob6 = Obsticales_1("Obasticals (6).png",(200,200),(-10))
list_of_objects.append(ob6)
ob2 = Obsticales_2("Obasticals (2).png",(90,Height+20),(-10),100,300)
list_of_objects.append(ob2)
ob5 = Obsticales_1("Obasticals (5).png",(200,200),(-10))
list_of_objects.append(ob5)
#[Main Function]******************************************
def main():
    os.system("cls")
    game_over = False
    Titling()
    choosing_bird()
    global countdown
    global first_time
    global number_of_object
    global bird_rectangle
    global speed_of_the_game
    global score
    while not game_over:
        controlling_the_speed_of_the_Frames_of_refreshing_the_screen()
        display_window()
        updating_screen()
        if countdown:
            score+=1
            if first_time:
                first_time = False
                location_of_obasticals[0] = Width
                for i in list_of_objects[number_of_object].rectangle:
                    i.x = Width
            location_of_obasticals[0]-=speed_of_the_game
            for i in list_of_objects[number_of_object].rectangle:
                i.x-=speed_of_the_game
                if bird_rectangle.colliderect(i):
                    time.sleep(1)
                    pygame.event.post(pygame.event.Event(Game_is_over))
            if location_of_obasticals[0]+210<0:
                if number_of_object+1 == len(list_of_objects):
                    number_of_object = -1
                    speed_of_the_game+=1
                number_of_object+=1
                first_time = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == Game_is_over:
                deafeted()
                game_over = True
    pygame.quit()
    os.system("exit")
if __name__ == "__main__":
    main()