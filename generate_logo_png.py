import os
from PIL import Image, ImageDraw

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def draw_logo(path=None):
    if path is None:
        path = os.path.join(ROOT_DIR, "buildingbrain_logo.png")
    img = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Pulse line path matching high-res vector geometry
    points = [
        (35, 160),
        (75, 160),
        (112, 85),
        (160, 235),
        (198, 132),
        (225, 160),
        (265, 160)
    ]
    
    # Draw cyan pulse line with smooth rounded joints
    draw.line(points, fill="#38bdf8", width=22, joint="round")
    
    # Draw dark slate circle node dot at upper right
    draw.ellipse([186, 58, 250, 122], fill="#3b4858")
    
    img.save(path)
    print("Saved high-res BUILDINGBRAIN logo PNG at:", path)

if __name__ == "__main__":
    draw_logo()
