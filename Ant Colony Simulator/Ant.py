from Constants import *
from random import randint, uniform
from math import cos, sin, radians
from Vector import *
import pygame

class Ant:

    antSpeed = 1
    smellRadius = 100
    showSmell = False
    showVelocity = False

    def __init__(self, startingPosition, colony): #constructor with a few parameters
        self.position = startingPosition
        self.maxSpeed = Ant.antSpeed
        self.velocity = Vector.Random(self.maxSpeed)
        self.size = 2
        self.smell = Ant.smellRadius
        self.colour = white
        self.hasFood = False
        self.colony = colony
        self.frames = framesUntilPheromone

        #wandering variables
        self.wanderChance = 0.1
        self.wanderRadius = 5
        self.wanderAngle = 1.5

    def draw(self, screen):
        pygame.draw.circle(screen, self.colour, self.position.xy(), self.size)
        if Ant.showSmell:
            pygame.draw.circle(screen, pink, self.position.xy(), self.smell, width = 1)
        if Ant.showVelocity:
                line_length = 20  # Length of the direction line
                direction_vector = Vector.angleToVector(self.velocity.Direction(), line_length)  # Create a vector pointing in the direction of the ant's velocity
                endpoint = Vector.add(self.position, direction_vector)  # Calculate the endpoint of the direction line
                pygame.draw.line(screen, purple, self.position.xy(), endpoint.xy(), width=2)  # Draw the direction line


    def update(self, foods, pheromones): #calling up all the functions instead of individually
        self.changeVar()
        target = self.getTarget(foods, pheromones)
        if target != None:
            self.velocity = target
            self.velocity = self.velocity.Scale(self.maxSpeed)
        self.position = Vector.add(self.position, self.velocity)


    def changeVar(self): #changing the constrollable variables
        self.maxSpeed = Ant.antSpeed
        self.smell = Ant.smellRadius

    def getTarget(self, foods, pheromones): #will return the vector of the target
        if not self.hasFood:
            closest = foods.closestFood(self.position)
            if closest == None:
                return self.backToColony(pheromones)
            self.leavePath(pheromones)
            return self.searchFoodorPheromone(closest, pheromones)
        else:
            self.leavePath(pheromones)
            return self.backToColony(pheromones)

    def leavePath(self, pheromones): #deposit pheromones
        if not self.hasFood:
            leave = 'home'
            self.velocity = self.velocity
        else:
            leave = 'food'
            self.velocity = self.velocity.Negative() # so the ants go back

        if self.frames == 0:
            pheromones.createPheromone(self.position, self.velocity, leave)
            self.frames = 5
        else:
            self.frames -= 1


    def searchFoodorPheromone(self, food, pheromones): #prioritsing the target
        distance = Vector.distance(self.position, food.position)

        if distance < (food.getSize() + 2):
            self.takeFood(food)
            return Vector()
        elif distance < self.smell:
            return self.goTo(food.position)
        else:
            return self.followPheromone(pheromones)

    def takeFood(self,food):
        food.steal()
        self.hasFood = True

    def goTo(self, target): # directly going to the target, returns a Vector
        desiredVelocity = Vector.sub(target, self.position).Normalise()
        desiredVelocity = Vector.mul(desiredVelocity, self.maxSpeed) #Vector to the target
        steeringForce = Vector.sub(desiredVelocity, self.velocity) #scaled version of target Vector (limiting the magnitude)
        wanderDirection = self.Wander().Scale(self.maxSpeed * 0.2) #adding in small amounts of wander
        steeringForce = Vector.add(steeringForce, wanderDirection)
        return steeringForce

    def backToColony(self, pheromones): #deposit or return to pheromone
        if Vector.withinRange(self.position, self.colony.position, self.colony.radius + 3) and self.hasFood:
            self.colony.giveFood()
            self.hasFood = False
            return Vector()
        else:
            home = self.goTo(self.colony.position)
            wanderDirection = self.Wander()
            wanderDirection = self.Wander().Scale(self.maxSpeed)
            direction = Vector.add(home, wanderDirection)
            return direction

    def bound(self): #allows the ants to flow
        if self.position.x < 0:
            self.position.x = width
        elif self.position.x > width:
            self.position.x = 0
        if self.position.y < 0:
            self.position.y = height
        elif self.position.y > height:
            self.position.y = 0

    def bound2(self): #binds the ants to the screen
        if self.position.x < 0 or self.position.x > width:
            self.velocity = self.velocity.NegativeX()  # Reverse the x component of the velocity
        if self.position.y < 0 or self.position.y > height:
            self.velocity = self.velocity.NegativeY()  # Reverse the y component of the velocity


    def followPheromone(self, pheromones): #remember to return a vector
        if not self.hasFood:
            want = 'food'
        else:
            want = 'home'

        #DO THIS, make it so only pheromones going in similar direction count to the influence
        direction, places = pheromones.pheromoneDirection(self.position, self.smell, want)
        direction = direction.Scale(self.maxSpeed * 0.3)
        places  = places.Scale(self.maxSpeed * 0)
        wanderDirection = self.Wander()
        wanderDirection = self.Wander().Scale(self.maxSpeed * 0.5)

        pheromoneInfluence = Vector.add(direction,places)
        direction = Vector.add(pheromoneInfluence, wanderDirection)
        return Vector.add(direction, self.velocity)

    def Wander(self):
        current = self.velocity.Direction()
        randomAngle = uniform(-self.wanderAngle, self.wanderAngle)
        combinedAngle = current + randomAngle
        newangle = Vector.angleToVector(combinedAngle, self.wanderRadius)

        return Vector.add(self.velocity, newangle)
