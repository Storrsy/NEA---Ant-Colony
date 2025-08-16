import pygame
from Constants import *
from Vector import *
from Ant import Ant
from Food import FoodManager
from Pheromone import PheromoneManager

pygame.font.init()
txtColour = white
txtFont = pygame.font.SysFont("Arial", 35)

class Colony:
    def __init__(self, position, radius, antNumber):
        self.position = position
        self.radius = radius
        self.fund = 0

        #attributes for ants
        self.antNumber = antNumber
        self.ants = self.InitialiseAnts()
        self.colour = green

    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, self.position.xy(), self.radius)
        text = txtFont.render(str(self.fund), True, txtColour)
        txtRectangle = text.get_rect(center = self.position.xy())
        screen.blit(text, txtRectangle)

        for ant in self.ants:
            ant.draw(screen)

    def InitialiseAnts(self):
        return [Ant(self.position, self) for _ in range(self.antNumber)]

    def update(self, foods, pheromones):
        for ant in self.ants:
            ant.update(foods, pheromones)
            ant.bound()

    def giveFood(self):
        self.fund += 1

class ColonyManager:
    def __init__(self, positions, radius, foodSize, antNumber):
        self.colonies = [Colony(position, radius, antNumber) for position in positions]
        self.food = FoodManager(foodSize, clusters)
        self.pheromone = PheromoneManager()

    def update(self):
        for colony in self.colonies:
            colony.update(self.food, self.pheromone)
        self.food.update()
        self.pheromone.update()

    def draw(self, screen):
        for colony in self.colonies:
            colony.draw(screen)
        self.food.draw(screen)
        self.pheromone.draw(screen)
