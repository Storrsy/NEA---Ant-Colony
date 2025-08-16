from Constants import *
from Vector import *
from random import randint
import pygame

class Food:
    def __init__(self, position, foodSize, colour):
        self.position = position
        self.fund = foodSize
        self.colour = colour

    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, self.position.xy(), self.getSize())

    def steal(self):
        self.fund -= 1

    def getSize(self): # make the food's radius smaller or larger
        if self.fund >= 25:
            return 25
        elif self.fund <= 5:
            return 5
        else:
            return self.fund

class FoodManager:
    def __init__(self, foodSize, clusters):
        self.colour = orange
        self.size = foodSize
        self.clusters = clusters
        self.foods = self.InitialiseFood()

    def InitialiseFood(self):
        return [Food(Vector(randint(0, width), randint(0, height)), self.size, self.colour) for _ in range(self.clusters)]

    def draw(self, screen):
        for food in self.foods:
            food.draw(screen)

    def closestFood(self, antPos):
        try:
            closestFood = self.foods[0]
            closestDistance = Vector.distance(antPos, closestFood.position)

            for food in self.foods[1:]:
                distance = Vector.distance(antPos, food.position)
                if distance < closestDistance:
                    closestFood = food
                    closestDistance = distance
            return closestFood

        except IndexError:
            return None

    def update(self):
        for food in self.foods:
            if food.fund <= 0:
                self.foods.remove(food)
                #self.foods.append(Food(Vector(randint(0, height), randint(0, height)), self.size, self.colour))

    def createFood(self, position):
        self.foods.append(Food(Vector(position[0], position[1]), self.size, self.colour))
