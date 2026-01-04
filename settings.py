import pygame
from pygame import Vector2 as V2
from random import choice

pygame.init()

RES = W,H = 800,600
HW, HH = W//2, H//2

SPEED_FACTOR = 200

class COLOR:
    bg = '#262626'

    obj = '#a34885'
    obj_outline = '#fffde0'
    
    @classmethod
    def random_obj_col(cls):
        return choice([cls.obj, '#a34848', '#8b48a3', '#6648a3', '#4874a3', '#48a3a1', '#48a374', '#56a348', '#92a348', '#a37148'])
    
