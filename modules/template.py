import cv2
import os

from modules.logger import logger

class Template:
    def __init__(self, filename: str, rect: tuple=None, grey=True):
        self.name = os.path.basename(filename).split('.')[0]
        self.image = cv2.imread(filename, cv2.IMREAD_UNCHANGED)
        self.grey = grey
        if self.image is None:
            logger.error(f"Failed to load template: {filename}")
            raise FileNotFoundError(f"Template file not found: {filename}")
        
        if rect is None:
            alpha = self.image[:, :, 3]
            coords = cv2.findNonZero(alpha)
            x, y, w, h = cv2.boundingRect(coords)
            self.rect = (x, y, w, h)
            self.image = self.image[y:y+h, x:x+w, :3]
        else:
            self.rect = rect
            if len(self.image.shape) == 3 and self.image.shape[2] == 4:
                self.image = self.image[:, :, :3]

        if self.grey and len(self.image.shape) == 3:
            self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        
        logger.debug(f"Loaded template '{self.name}' with rect {self.rect}.")

    def __str__(self):
        return self.name
    
    def match(self, screenshot, offset=10, similarity=0.87, scale=(1,)):
        if screenshot is None or self.image is None:
            return False
        
        if self.rect is not None:
            x, y, w, h = self.rect
            
            h_img, w_img = screenshot.shape[:2]
            x1 = max(0, x - offset)
            y1 = max(0, y - offset)
            x2 = min(w_img, x + w + offset)
            y2 = min(h_img, y + h + offset)

            roi = screenshot[y1:y2, x1:x2]
        else:
            roi = screenshot

        if self.grey:
            roi_process = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        else:
            roi_process = roi

        best_max_val = -1.0
        for s in scale:
            if s == 1:
                scaled_template = self.image
            else:
                width = int(self.image.shape[1] * s)
                height = int(self.image.shape[0] * s)
                if width <= 0 or height <= 0:
                    continue
                scaled_template = cv2.resize(self.image, (width, height))
            
            if roi_process.shape[0] < scaled_template.shape[0] or roi_process.shape[1] < scaled_template.shape[1]:
                continue

            res = cv2.matchTemplate(roi_process, scaled_template, cv2.TM_CCOEFF_NORMED)
            _, max_val, _, _ = cv2.minMaxLoc(res)
            
            if max_val > best_max_val:
                best_max_val = max_val

        return similarity if best_max_val >= similarity else 0


# --- Templates ---
TP_CLOCK = Template("./assets/templates/CLOCK.png")
TP_EMPTY_COFFEE = Template("./assets/templates/EMPTY_COFFEE.png")
TP_EMPTY_TOAST = Template("./assets/templates/EMPTY_TOAST.png")
TP_EMPTY_CROISSANT = Template("./assets/templates/EMPTY_CROISSANT.png")
TP_EMPTY_CAKE = Template("./assets/templates/EMPTY_CAKE.png")

TP_CAKE1 = Template("./assets/templates/CAKE1.png", rect=(240, 100, 700, 220))
TP_CAKE2 = Template("./assets/templates/CAKE2.png", rect=(240, 100, 700, 220))
TP_CAKE3 = Template("./assets/templates/CAKE3.png", rect=(240, 100, 700, 220))
TP_CAKE3_DISTINCT = Template("./assets/templates/CAKE3_SMALL.png", rect=(240, 100, 700, 220), grey=False)
TP_CAKE4 = Template("./assets/templates/CAKE4.png", rect=(240, 100, 700, 220))
TP_CAKE4_DISTINCT = Template("./assets/templates/CAKE4_SMALL.png", rect=(240, 100, 700, 220), grey=False)
TP_CAKE5 = Template("./assets/templates/CAKE5.png", rect=(240, 100, 700, 220))
TP_CROISSANT1 = Template("./assets/templates/CROISSANT1.png", rect=(240, 100, 700, 220))
TP_CROISSANT2 = Template("./assets/templates/CROISSANT2.png", rect=(240, 100, 700, 220))
TP_CROISSANT2_DISTINCT = Template("./assets/templates/CROISSANT2_SMALL.png", rect=(240, 100, 700, 220), grey=False)
TP_CROISSANT3 = Template("./assets/templates/CROISSANT3.png", rect=(240, 100, 700, 220))
TP_CROISSANT3_DISTINCT = Template("./assets/templates/CROISSANT3_SMALL.png", rect=(240, 100, 700, 220), grey=False)
TP_TOAST1 = Template("./assets/templates/TOAST1.png", rect=(240, 100, 700, 220))
TP_TOAST2 = Template("./assets/templates/TOAST2.png", rect=(240, 100, 700, 220))
TP_TOAST3 = Template("./assets/templates/TOAST3.png", rect=(240, 100, 700, 220))
TP_HOT_COFFEE1 = Template("./assets/templates/HOT_COFFEE1.png", rect=(240, 100, 700, 220))
TP_HOT_COFFEE2 = Template("./assets/templates/HOT_COFFEE2.png", rect=(240, 100, 700, 220))
TP_HOT_COFFEE3 = Template("./assets/templates/HOT_COFFEE3.png", rect=(240, 100, 700, 220))
TP_ICED_COFFEE1 = Template("./assets/templates/ICED_COFFEE1.png", rect=(240, 100, 700, 220))
TP_ICED_COFFEE2 = Template("./assets/templates/ICED_COFFEE2.png", rect=(240, 100, 700, 220))
TP_ICED_COFFEE3 = Template("./assets/templates/ICED_COFFEE3.png", rect=(240, 100, 700, 220))
TP_ICED_COFFEE4 = Template("./assets/templates/ICED_COFFEE4.png", rect=(240, 100, 700, 220))