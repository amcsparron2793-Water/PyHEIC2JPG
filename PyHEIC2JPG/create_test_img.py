from PIL import Image, ImageDraw
import pillow_heif


class TestTurtle:
    EYE_WIDTH_DEFAULT = 1
    SMILE_WIDTH_DEFAULT = 2
    BODY_WIDTH_DEFAULT = 3
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)
    DEFAULT_IMAGE_SIZE = (500, 500)
    DEFAULT_IMAGE_MODE = "RGB"

    def __init__(self, image_size=DEFAULT_IMAGE_SIZE, image_mode=DEFAULT_IMAGE_MODE, image_bg_color=WHITE,
                 turtle_color=GREEN, turtle_outline=BLACK, eye_color=WHITE, **kwargs):
        self.image_size = image_size
        self.image_mode = image_mode
        self.image_bg_color = image_bg_color
        self.turtle_color = turtle_color
        self.turtle_outline = turtle_outline
        self.eye_color = eye_color
        
        self.eye_width = kwargs.get('eye_width', TestTurtle.EYE_WIDTH_DEFAULT)
        self.smile_width = kwargs.get('smile_width', TestTurtle.SMILE_WIDTH_DEFAULT)
        self.body_width = kwargs.get('body_width', TestTurtle.BODY_WIDTH_DEFAULT)
        
        self.draw, self.image = self.prep_img()

    def prep_img(self):
        # Create a blank image with white background
        image = Image.new(self.image_mode, self.image_size, self.image_bg_color)
        draw = ImageDraw.Draw(image)
        return draw, image

    def draw_body_head(self):
        # Draw a cartoon-like turtle (basic shapes for simplicity)
        # Main body - a green ellipse
        self.draw.ellipse([150, 200, 350, 400], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.body_width)

        # Head - a circle
        self.draw.ellipse([180, 120, 280, 220], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.body_width)

    def draw_eyes(self):
        # Eyes - two small white circles
        self.draw.ellipse([200, 150, 220, 170], fill=self.eye_color, outline=self.turtle_outline,
                          width=self.eye_width)
        self.draw.ellipse([240, 150, 260, 170], fill=self.eye_color, outline=self.turtle_outline,
                          width=self.eye_width)
        # Pupils - two smaller black circles
        self.draw.ellipse([210, 160, 215, 165], fill=self.turtle_outline)
        self.draw.ellipse([250, 160, 255, 165], fill=self.turtle_outline)

        # Smile - an arc
        self.draw.arc([190, 170, 270, 210], start=0, end=180, fill=self.turtle_outline,
                      width=self.smile_width)

    def draw_legs(self):
        # Legs - four green ellipses
        self.draw.ellipse([100, 260, 150, 310], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.smile_width)
        self.draw.ellipse([350, 260, 400, 310], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.smile_width)
        self.draw.ellipse([170, 400, 220, 450], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.smile_width)
        self.draw.ellipse([280, 400, 330, 450], fill=self.turtle_color, outline=self.turtle_outline,
                          width=self.smile_width)

    def save_image(self, heic_image_path="./turtle_image.heic"):
        # Save the image as .HEIC using pillow-heif
        heif_file = pillow_heif.from_pillow(self.image)
        heif_file.save(heic_image_path)
        jpg_image_path = heic_image_path.replace(".heic", ".jpg")
        self.image.save(jpg_image_path)
        print(f"Image saved as {heic_image_path} and {jpg_image_path}")

    def create_default_turtle(self, **kwargs):
        print("drawing turtle")
        self.draw_body_head()
        self.draw_eyes()
        self.draw_legs()
        self.save_image(kwargs.get("heic_image_path", "./turtle_image.heic"))


if __name__ == '__main__':
    tt = TestTurtle()
    tt.create_default_turtle()