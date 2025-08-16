from Constants import *
import pygame

class Slider:
    def __init__(self, pos: tuple, size: tuple, initialValue: float, min: int, max: int, name: str) -> None:
        self.pos = pos
        self.size = size

        self.sliderLeftPos = self.pos[0] - (size[0]//2)
        self.sliderRightPos = self.pos[0] + (size[0]//2)
        self.sliderTopPos = self.pos[1] - (size[1]//2)

        self.min = min
        self.max = max
        self.initialVal = (self.sliderRightPos - self.sliderLeftPos) * initialValue #for a percentage

        self.containerRect = pygame.Rect(self.sliderLeftPos, self.sliderTopPos, self.size[0], self.size[1])
        self.handleRect = pygame.Rect(self.sliderLeftPos + self.initialVal - 5, self.sliderTopPos, 10, self.size[1])

        self.name = name
        self.font = pygame.font.Font(None, 36)

    def draw(self, screen):
        pygame.draw.rect(screen, gray, self.containerRect)
        pygame.draw.rect(screen, blue, self.handleRect)

        if self.getVal() <= 0.9:
            valueText = self.font.render(f"{self.name}: {round(float(self.getVal()), 4)}", True, white)
        else:
            valueText = self.font.render(f"{self.name}: {int(self.getVal())}", True, white)
        text_rect = valueText.get_rect(center = (self.containerRect.centerx, self.containerRect.centery - 30))
        screen.blit(valueText, text_rect)

    def handleEvent(self):
         mouse_pos = pygame.mouse.get_pos()
         mouse_click = pygame.mouse.get_pressed()
         if self.containerRect.collidepoint(mouse_pos) and mouse_click[0]:
            self.handleRect.centerx = mouse_pos[0]

    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()
        if self.containerRect.collidepoint(mouse_pos) and mouse_click[0]:
            self.handleEvent()

    def getVal(self):
         valRange = self.sliderRightPos - self.sliderLeftPos - 1
         buttonVal = self.handleRect.centerx - self.sliderLeftPos

         return (buttonVal/ valRange)*(self.max - self.min) + self.min #uses a percentage to get the value


class Button:
    def __init__(self, pos: tuple, size: tuple, state: bool, text: str) -> None:
        self.pos = pos
        self.rect = pygame.Rect(pos[0] - (size[0] // 2), pos[1], size[0], size[1])
        self.size = size
        self.state = state
        self.font = pygame.font.Font(None, 36)
        self.text = text

        self.colour = blue
        self.originalColour = blue
        self.clickColour = red

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)
        textSurface = self.font.render(self.text, True, (255, 255, 255))
        textRect = textSurface.get_rect(center=self.rect.center)
        screen.blit(textSurface, textRect)

    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = pygame.mouse.get_pressed()
        if self.rect.collidepoint(mouse_pos) and mouse_click[0]:
            self.handleEvent()

    def handleEvent(self):
        self.state = not self.state
        if self.colour == self.originalColour:
            self.colour = self.clickColour
        else:
            self.colour = self.originalColour

    def getVal(self):
        return self.state

font = pygame.font.Font(None, 24)

class TextBox:
    def __init__(self, x, y, width, height, message):
        self.rect = pygame.Rect(x, y, width, height)
        self.message = message

    def draw(self, screen):
        lines = []
        words = self.message.split(' ')
        width, _ = font.size(self.message)
        max_width = self.rect.width

        while words:
            line = ''
            while words and font.size(line + words[0])[0] <= max_width:
                line += (words.pop(0) + ' ')
            lines.append(line)

        y = self.rect.top
        for line in lines:
            textSurface = font.render(line, True, white)
            screen.blit(textSurface, (self.rect.left, y))
            y += font.get_linesize()
