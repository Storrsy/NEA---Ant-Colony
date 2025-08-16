from pygame import display
display.init()

width = 1000
height = 700
#options below for whole screen
screen_info = display.Info()
width = screen_info.current_w
height = screen_info.current_h

#ants:
antNumber = 20
framesUntilPheromone = 10

#pheromones:
pheromoneRadius = 1
pheromoneSpacing = 2

#food:
clusters = 1
foodSize = 50

#colours:
black = (0, 0, 0)
white = (255, 255, 255)
green = (50,205,50)
orange = (255, 165, 0)
red = (255,0,0)
blue = (0,0, 255)
pink = (255,192,203)
gray = (200,200,200)
purple = (160,32,240)
yellow = (255,255,0)
