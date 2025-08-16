import pygame
from Constants import *
from Colony import ColonyManager
from Food import FoodManager
from Vector import *
from menu import *

# for adjusting
from Ant import Ant
from Pheromone import Pheromone

pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Ant Colony Simulator")
clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)

def main():
    colonies = []
    newColony(10, 10, colonies)
    colonyMoving = None

    infomationBox = TextBox(width - 250, 20, 220, 50, "Drag the green circles to whatever position you want Press space to start the simulation")

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                elif event.key == pygame.K_SPACE:
                    colonies.pop() #remove the one made in the top left
                    Sim(colonies)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    for colony in colonies:
                        if colony.collidepoint(event.pos):
                            colonyMoving = colony
                            break
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if colonyMoving:
                        colonyMoving = None
                        newColony(10, 10, colonies)

        screen.fill((0, 0, 0))

        for colony in colonies:
            pygame.draw.circle(screen, green, colony.center, colony.width // 2)

        if colonyMoving:
            colonyMoving.center = mouse_pos

        infomationBox.draw(screen)

        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

def newColony(x, y, colonies):
    colony = pygame.Rect(x, y, 50, 50)
    colonies.append(colony)

def Sim(movedColonies):
    options = [
    Slider((width//2, 75), (300,30) ,0.2, 0, 5, 'Ant Speed'),
    Slider((width//2, 150), (300,30) ,0.33, 0, 300, 'Ant Sensory Radius'),
    Button((width//2, 225), (300, 30), False, 'Show Sensory Radius'),
    Slider((width//2, 300), (300,30) ,0.2, 0.0001, 0.005, 'Pheromone Decay rate'),
    Button((width//2, 375), (300, 30), False, 'Show Direction')
]
    positions = [Vector(colonyPos.centerx, colonyPos.centery) for colonyPos in movedColonies]
    colonies = ColonyManager(positions, 25, foodSize, antNumber)
    showing = False
    paused = False

    infomationBox = TextBox(width - 250, 20, 220, 50, "Press escape key to toggle settings")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_ESCAPE:
                    showing = not showing
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and not showing:
                    position = pygame.mouse.get_pos()
                    colonies.food.createFood(position)

        if not paused:
            screen.fill(black)
            colonies.update()
            colonies.draw(screen)
            if showing:
                drawSettingsScreen(screen, options)

            infomationBox.draw(screen)

            pygame.display.flip()
            clock.tick(60)

    pygame.quit()

def drawSettingsScreen(screen, options):
    settingsSurface = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    settingsSurface.fill((0, 0, 0, 128))

    for item in options:
        item.update()
        item.draw(settingsSurface)
    change(options)
    screen.blit(settingsSurface, (0, 0))

def change(options):
    Ant.antSpeed = options[0].getVal()
    Ant.smellRadius = options[1].getVal()
    Ant.showSmell = options[2].getVal()
    Pheromone.decayRate = options[3].getVal()
    Ant.showVelocity = options[4].getVal()


if __name__ == "__main__":
    main()
