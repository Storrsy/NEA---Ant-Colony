from Vector import *
from Constants import *
import pygame.gfxdraw
import pygame

class Pheromone:

    decayRate = 0.002

    def __init__(self, position, direction, type):
        self.position = position
        self.direction = direction
        self.strength = 1
        self.intensity = 1
        self.decayRate = Pheromone.decayRate
        self.type = type
        if self.type == 'food':
            self.colour = red
        else:
            self.colour = blue
        self.radius = 2

    def draw(self, screen):
        alpha = max(0, int(255 * self.intensity))
        alphaColour = self.colour + (alpha,)
        pygame.gfxdraw.filled_circle(screen, self.position.xy()[0], self.position.xy()[1], self.radius,alphaColour)

    def update(self):
        self.changeVar()
        self.intensity -= self.decayRate

    def changeVar(self): #changing the constrollable variables
        self.decayRate = Pheromone.decayRate

    def Collect(self, pheromoneB): # DO THIS, should hopefully make more efficient
        dposition = Vector.Average([self.position, pheromoneB.position])
        ddirection = Vector.Average([self.direction, pheromoneB.direction])

        combinedStrength = min(self.strength + pheromoneB.strength, 1)

        self.position = dposition
        self.direction = ddirection
        self.strength = combinedStrength

class PheromoneManager:
    def __init__(self):
        self.pheromoneHome = []
        self.pheromoneFood = []
        self.radius = pheromoneRadius
        self.minimumDistance = pheromoneSpacing

    def update(self):
        for pheromoneList in [self.pheromoneHome, self.pheromoneFood]:
            for pheromone in pheromoneList:
                if pheromone.intensity <= 0:
                    pheromoneList.remove(pheromone)
                else:
                    pheromone.update()

    def draw(self, screen):
        for pheromoneList in [self.pheromoneHome, self.pheromoneFood]:
            for pheromone in pheromoneList:
                pheromone.draw(screen)

    def createPheromone(self, position, direction, pheromoneType):
            newPheromone = Pheromone(position, direction, pheromoneType)

            # Check if there are existing pheromones of the same type to collect
            if pheromoneType == 'food':
                existingPheromones = self.pheromoneFood
            else:
                existingPheromones = self.pheromoneHome

            for existingPheromone in existingPheromones:
                # Check if the new pheromone is within a spacing range of an existing one
                if Vector.withinRange(newPheromone.position, existingPheromone.position, self.minimumDistance):
                    # Collect the influence of the new pheromone on the existing one
                    existingPheromone.Collect(newPheromone)
                    #break
                    return

            # Add the new pheromone to the appropriate list
            if pheromoneType == 'food':
                self.pheromoneFood.append(newPheromone)
            else:
                self.pheromoneHome.append(newPheromone)


    def pheromoneDirection(self, position, dist, type):
        pheromoneDirections = []
        pheromoneLocations = []

        if type == "food":
            pheromones = self.pheromoneFood
        else:
            pheromones = self.pheromoneHome

        for pheromone in pheromones:
            if Vector.withinRange(pheromone.position, position, dist):
                pheromoneDirections.append(pheromone.direction)
                pheromoneLocations.append(pheromone.position)

        return Vector.Average(pheromoneDirections), Vector.Average(pheromoneLocations)
