import time
import ctypes
import sys
import threading
import os
from modules.logger import logger

if not ctypes.windll.shell32.IsUserAnAdmin():
    logger.error("This script must be run as administrator.")
    sys.exit(1)

from modules.controller import Controller
from modules.template import *
from modules.levels import *
from modules.yolo import YOLO

class Timer:
    def __init__(self, interval, default=True):
        self.last_time = 0
        self.interval = interval
        self.default = default
    
    @property
    def ok(self):
        return time.time() - self.last_time > self.interval if self.last_time != 0 else self.default
    
    def reset(self):
        self.last_time = time.time()

logger.info("Initializing controllers...")

controller = Controller()
def listen_stop_event():
    # VK_OEM_3 is the ` key on most US keyboards
    VK_BACKTICK = 0xC0
    while True:
        if ctypes.windll.user32.GetAsyncKeyState(VK_BACKTICK) & 0x8000:
            logger.info("'`' key detected. Terminating...")
            os._exit(0)
        time.sleep(0.1)
threading.Thread(target=listen_stop_event, daemon=True).start()

CUT_TOAST = (90, 700)
CUT_CROISSANT = (500, 700)
BAKE_CAKE = (660, 700)
MAKE_COFFFE = (1040, 700)
HAMMER = (70, 330)

SCALE = (1, 1.15, 0.75)

yolo = YOLO('./assets/models/red_scarf.onnx')

def wait_until_appear(template, timeout):
    logger.debug(f"Waiting for {template} with timeout {timeout}s...")
    start_time = time.time()
    for frame in controller.loop():
        if template.match(frame):
            logger.debug(f"Found {template}.")
            time.sleep(0.1)
            return
        if time.time() - start_time > timeout:
            logger.warning(f"Wait for {template} timeout after {timeout}s.")
            raise TimeoutError(f"Wait for {template} failed after {timeout}s.")

def click(pos):
    controller.mouse_click(pos)
    time.sleep(0.28)

def ensure_no_red_scarf():
    red_scarf_count = yolo.count(controller.screenshot())
    while red_scarf_count > 0:
        for _ in range(red_scarf_count):
            click(HAMMER)
        red_scarf_count = yolo.count(controller.screenshot())

def handle_items(frame, items):
    for item in items:
        if item.template.match(frame, scale=SCALE):
            for pos in item.pos[:-1]:
                click(pos)
            ensure_no_red_scarf()
            click(item.pos[-1])

def main():
    templates = LEVELS[input("Enter level: ")]
    toasts = [template for template in templates if template.type == "TOAST"]
    croissants = [template for template in templates if template.type == "CROISSANT"]
    cakes = [template for template in templates if template.type == "CAKE"]
    coffees = [template for template in templates if template.type == "HOT_COFFEE" or template.type == "ICED_COFFEE"]
    
    logger.info("Waiting for game to start...")
    wait_until_appear(TP_CLOCK, 300)
    logger.info('Game started!')
    
    board_timer = Timer(1.5)
    toast_timer = Timer(1.5, default=False)
    croissant_timer = Timer(1.5, default=False)
    cake_timer = Timer(1.5)
    coffee_machine_timer = Timer(1.5)
    coffee_timer = Timer(0.9, default=False)
    
    for frame in controller.loop(interval=0):
        if coffee_machine_timer.ok and TP_EMPTY_COFFEE.match(frame):
            click(MAKE_COFFFE)
            coffee_machine_timer.reset()
            coffee_timer.reset()
        if board_timer.ok and TP_EMPTY_TOAST.match(frame):
            click(CUT_TOAST)
            board_timer.reset()
            toast_timer.reset()
        if board_timer.ok and TP_EMPTY_CROISSANT.match(frame):
            click(CUT_CROISSANT)
            board_timer.reset()
            croissant_timer.reset()
        if cake_timer.ok and TP_EMPTY_CAKE.match(frame):
            click(BAKE_CAKE)
            cake_timer.reset()

        red_scarf_count = yolo.count(frame)
        if red_scarf_count > 0:
            logger.debug(f"Found red scarf count: {red_scarf_count}")
            for _ in range(red_scarf_count):
                click(HAMMER)
            continue
        
        if coffee_timer.ok:
            handle_items(frame, coffees)
        if toast_timer.ok:
            handle_items(frame, toasts)
        if croissant_timer.ok:
            handle_items(frame, croissants)
        if cake_timer.ok:
            handle_items(frame, cakes)


if __name__ == "__main__":
    main()