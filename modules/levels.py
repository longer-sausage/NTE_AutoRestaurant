from modules.template import TP_CAKE3_DISTINCT
from modules.template import TP_CROISSANT2_DISTINCT
from modules.template import *

class Item:
    def __init__(self, template, pos_idx):
        self.template = template

        if self.template.name.startswith('CAKE'):
            self.type = 'CAKE'
        elif self.template.name.startswith('TOAST'):
            self.type = 'TOAST'
        elif self.template.name.startswith('CROISSANT'):
            self.type = 'CROISSANT'
        elif self.template.name.startswith('HOT_COFFEE'):
            self.type = 'HOT_COFFEE'
        elif self.template.name.startswith('ICED_COFFEE'):
            self.type = 'ICED_COFFEE'
        else:
            raise ValueError(f"Unknown template name: {self.template.name}")

        match self.type:
            case "TOAST":
                self.pos = [TOAST, ITEM_POS[pos_idx]]
            case "CROISSANT":
                self.pos = [CROISSANT, ITEM_POS[pos_idx]]
            case "CAKE":
                self.pos = [CAKE, ITEM_POS[pos_idx]]
            case "HOT_COFFEE":
                self.pos = [COFFEE_CUP, COFFFE, ITEM_POS[pos_idx]]
            case "ICED_COFFEE":
                self.pos = [COFFEE_GLASS, COFFFE, ITEM_POS[pos_idx]]

TOAST = (90, 550)
CROISSANT = (430, 550)
CAKE = (850, 700)
COFFFE = (1190, 700)
COFFEE_CUP = (840, 570)
COFFEE_GLASS = (1210, 570)
ITEM_POS = [
    (50, 450),
    (160, 450),
    (270, 450),
    (370, 450),
    (490, 450),
    (600, 450),
    (710, 450),
    (810, 450),
    (920, 450),
    (1020, 450),
    (1140, 450),
    (1250, 450)
]

LEVELS = {
    "1-1": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9)
    ],
    "1-2": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-3": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-4": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-5": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-6": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-7": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-8": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-9": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "1-10": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6)
    ],
    "2-1": [
        Item(TP_ICED_COFFEE2, 9),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 1),
        Item(TP_CROISSANT2, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5)
    ],
    "2-2": [
        Item(TP_ICED_COFFEE1, 10),
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6),
        Item(TP_HOT_COFFEE2, 9),
        Item(TP_CAKE2, 5)
    ],
    "2-3": [
        Item(TP_TOAST1, 1),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6),
        Item(TP_ICED_COFFEE2, 9),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_CAKE2, 5),
        Item(TP_CAKE3, 4)
    ],
    "2-4": [
        Item(TP_ICED_COFFEE2, 9),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 1),
        Item(TP_CROISSANT2, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5)
    ],
    "2-5": [
        Item(TP_ICED_COFFEE2, 9),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 1),
        Item(TP_CROISSANT2, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5)
    ],
    "2-6": [
        Item(TP_HOT_COFFEE1, 8),
        Item(TP_TOAST1, 3),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6),
        Item(TP_ICED_COFFEE2, 10),
        Item(TP_HOT_COFFEE2, 9),
        Item(TP_TOAST2, 0),
        Item(TP_CROISSANT2, 1),
        Item(TP_CAKE2, 5),
        Item(TP_CAKE3, 4)
    ],
    "2-7": [
        Item(TP_CAKE1, 6),
        Item(TP_CAKE2, 5),
        Item(TP_CAKE3, 4),
    ],
    "2-8": [
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_CAKE1, 6),
        Item(TP_ICED_COFFEE2, 10),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_CAKE2, 5),
        Item(TP_CAKE3, 4),
    ],
    "2-9": [
        Item(TP_ICED_COFFEE1, 9),
        Item(TP_TOAST1, 3),
        Item(TP_CROISSANT1, 2),
        Item(TP_CAKE1, 6),
        Item(TP_ICED_COFFEE2, 10),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 0),
        Item(TP_CROISSANT2, 1),
        Item(TP_CAKE2, 5),
        Item(TP_CAKE3, 4)
    ],
    "2-10": [
        Item(TP_ICED_COFFEE2, 9),
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 1),
        Item(TP_CROISSANT2, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5)
    ],
    "3-1": [
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_ICED_COFFEE4, 10),
        Item(TP_CROISSANT3, 2),
        Item(TP_TOAST3, 1),
        Item(TP_CAKE4, 6),
        Item(TP_CAKE5, 5)
    ],
    "3-2": [
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_ICED_COFFEE4, 10),
        Item(TP_CROISSANT3, 2),
        Item(TP_TOAST3, 1),
        Item(TP_CAKE4, 6),
        Item(TP_CAKE5, 5)
    ],
    "3-3": [
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_CAKE4, 6),
        Item(TP_CAKE5, 5)
    ],
    "3-4": [
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_TOAST3, 2),
        Item(TP_CAKE4, 6),
        Item(TP_CAKE5, 5)
    ],
    "3-5": [
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_CROISSANT3, 2),
        Item(TP_TOAST3, 1),
        Item(TP_CAKE4, 6),
        Item(TP_CAKE5, 5)
    ],
    "3-6": [
        Item(TP_TOAST2, 3),
        Item(TP_CROISSANT2_DISTINCT, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3_DISTINCT, 5),
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_ICED_COFFEE4, 10),
        Item(TP_CROISSANT3_DISTINCT, 1),
        Item(TP_TOAST3, 0),
        Item(TP_CAKE4_DISTINCT, 4),
        Item(TP_CAKE5, 7)
    ],
    "3-7": [
        Item(TP_TOAST1, 2),
        Item(TP_TOAST2, 1),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5),
        Item(TP_TOAST3, 3),
        Item(TP_CAKE5, 4)
    ],
    "3-8": [
        Item(TP_TOAST1, 2),
        Item(TP_TOAST2, 1),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5),
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_TOAST3, 3),
        Item(TP_CAKE5, 4)
    ],
    "3-9": [
        Item(TP_TOAST2, 3),
        Item(TP_CROISSANT2_DISTINCT, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3_DISTINCT, 5),
        Item(TP_HOT_COFFEE3, 8),
        Item(TP_ICED_COFFEE3, 9),
        Item(TP_ICED_COFFEE4, 10),
        Item(TP_CROISSANT3_DISTINCT, 1),
        Item(TP_TOAST3, 0),
        Item(TP_CAKE4_DISTINCT, 4),
        Item(TP_CAKE5, 7)
    ],
    "3-10": {
        Item(TP_HOT_COFFEE2, 8),
        Item(TP_TOAST2, 3),
        Item(TP_CROISSANT2_DISTINCT, 2),
        Item(TP_CAKE2, 6),
        Item(TP_CAKE3, 5),
        Item(TP_HOT_COFFEE3, 9),
        Item(TP_ICED_COFFEE3, 10),
        Item(TP_CROISSANT3_DISTINCT, 1),
        Item(TP_TOAST3, 0),
    }
}