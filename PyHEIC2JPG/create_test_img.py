# pylint: disable=line-too-long
# pylint: disable=import-error

from PIL import Image, ImageDraw
import pillow_heif


class _Imager:
    """
    A class responsible for creating, manipulating, and saving images. It provides methods to initialize
    a blank image with specific parameters such as size, mode, and background color, and to save the
    image in multiple formats (HEIC and JPG).
    """
    DEFAULT_IMAGE_SIZE = (500, 500)
    DEFAULT_IMAGE_MODE = "RGB"
    WHITE = (255, 255, 255)

    def __init__(self, image_size=DEFAULT_IMAGE_SIZE, image_mode=DEFAULT_IMAGE_MODE, image_bg_color=WHITE):
        self.image_size = image_size
        self.image_mode = image_mode
        self.image_bg_color = image_bg_color
        self.brush, self.image = self.prep_img()

    def prep_img(self):
        """
        Creates a blank image with a specified background color and size.

        This method initializes an image with dimensions and background color defined
        by the class properties `image_size`, `image_mode`, and `image_bg_color`. An
        ImageDraw object is also created to allow drawing operations on the image.

        Returns:
        draw: An ImageDraw object used for drawing on the created image.
        image: The newly created blank image.
        """
        # Create a blank image with white background
        image = Image.new(self.image_mode, self.image_size, self.image_bg_color)
        draw = ImageDraw.Draw(image)
        return draw, image

    def save_image(self, heic_image_path="./turtle_image.heic"):
        """
        Saves the current image in both HEIC and JPG formats.

        Parameters:
        heic_image_path: str
            The file path where the HEIC image will be saved. Default is "./turtle_image.heic".

        The function converts the current image to HEIC format and saves it using the pillow-heif library.
        Additionally, the image is saved in JPG format at a path derived from the specified HEIC file path
        by replacing the ".heic" extension with ".jpg".
        A message with the file paths of the saved images is printed.
        """
        # Save the image as .HEIC using pillow-heif
        heif_file = pillow_heif.from_pillow(self.image)
        heif_file.save(heic_image_path)
        jpg_image_path = heic_image_path.replace(".heic", ".jpg")
        self.image.save(jpg_image_path)
        print(f"Image saved as {heic_image_path} and {jpg_image_path}")


class TestTurtle:
    """
    TestTurtle

    This class is responsible for creating a cartoon-like visual representation of a turtle.
     It utilizes basic geometric shapes such as ellipses and circles to construct the turtle's
     body, head, eyes, and legs. The configuration for colors, outline, and widths is
     customizable through both default values and parameter overrides during instance initialization.

    Attributes:
    EYE_WIDTH_DEFAULT: Default line width for the turtle's eyes.
    SMILE_WIDTH_DEFAULT: Default line width for the turtle's smile.
    BODY_WIDTH_DEFAULT: Default line width for the turtle's body outline.
    BLACK: RGB value for the black color used in outlines and pupils.
    WHITE: RGB value for the white color used in the turtle's eyes.
    GREEN: RGB value for the green color used as the turtle's default body color.

    Methods:
    __init__: Initializes the turtle's attributes, including configurable colors and dimensions.
    draw_body_head: Draws the main body and head of the turtle using ellipses and circles.
    draw_eyes: Draws the eyes, pupils, and a smile for the turtle.
    draw_legs: Draws the turtle's legs using ellipses positioned around the body.
    create_default_turtle: Generates a complete turtle image by sequentially calling other methods, and optionally saves it to a specified file path.
    """
    EYE_WIDTH_DEFAULT = 1
    SMILE_WIDTH_DEFAULT = 2
    BODY_WIDTH_DEFAULT = 3
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)

    def __init__(self, turtle_color=GREEN, turtle_outline=BLACK, eye_color=WHITE, **kwargs):
        self.turtle_color = turtle_color
        self.turtle_outline = turtle_outline
        self.eye_color = eye_color

        self.eye_width = kwargs.get('eye_width', TestTurtle.EYE_WIDTH_DEFAULT)
        self.smile_width = kwargs.get('smile_width', TestTurtle.SMILE_WIDTH_DEFAULT)
        self.body_width = kwargs.get('body_width', TestTurtle.BODY_WIDTH_DEFAULT)
        self.imager = _Imager()

    def draw_body_head(self):
        """
        Draws the main body and head of a cartoon-like turtle using basic shapes.

        The main body is represented as a green ellipse,
        while the head is represented as a smaller circle above the body.
        Parameters like color, outline, and width are configured using instance attributes.
        """
        # Draw a cartoon-like turtle (basic shapes for simplicity)
        # Main body - a green ellipse
        self.imager.brush.ellipse([150, 200, 350, 400], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.body_width)

        # Head - a circle
        self.imager.brush.ellipse([180, 120, 280, 220], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.body_width)

    def draw_eyes(self):
        """
        Draws a turtle's facial features including eyes and a smile.

        The method creates and draws:
        - Eyes: Two white circular shapes with a specified eye color and outline.
        These represent the turtle's eyes.
        - Pupils: Two smaller black circular shapes representing the pupils of the eyes.
        - Smile: A curved arc depicting the turtle's smile, drawn with a specified outline width and position.
        """
        # Eyes - two small white circles
        self.imager.brush.ellipse([200, 150, 220, 170], fill=self.eye_color, outline=self.turtle_outline,
                                  width=self.eye_width)
        self.imager.brush.ellipse([240, 150, 260, 170], fill=self.eye_color, outline=self.turtle_outline,
                                  width=self.eye_width)
        # Pupils - two smaller black circles
        self.imager.brush.ellipse([210, 160, 215, 165], fill=self.turtle_outline)
        self.imager.brush.ellipse([250, 160, 255, 165], fill=self.turtle_outline)

        # Smile - an arc
        self.imager.brush.arc([190, 170, 270, 210], start=0, end=180, fill=self.turtle_outline,
                              width=self.smile_width)

    def draw_legs(self):
        """
        Draws the legs of the turtle using four green ellipses.
        The color, outline, and width of the ellipses are based on
        the specified turtle attributes (turtle_color, turtle_outline, smile_width).
        Each ellipse represents one leg of the turtle, drawn at specific coordinates
        to place them proportionally on the turtle's body.
        """
        # Legs - four green ellipses
        self.imager.brush.ellipse([100, 260, 150, 310], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.smile_width)
        self.imager.brush.ellipse([350, 260, 400, 310], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.smile_width)
        self.imager.brush.ellipse([170, 400, 220, 450], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.smile_width)
        self.imager.brush.ellipse([280, 400, 330, 450], fill=self.turtle_color, outline=self.turtle_outline,
                                  width=self.smile_width)

    def create_default_turtle(self, **kwargs):
        """
        Creates a default turtle illustration.

        This method generates a visual representation of a turtle by
        sequentially drawing its body, head, eyes, and legs.
        The generated image can be saved to a specified file path
        or defaults to './turtle_image.heic'.

        Parameters:
        kwargs: Additional optional keyword arguments.
            heic_image_path (str): Path where the generated image is saved. Defaults to "./turtle_image.heic".

        Side Effects:
        Prints "drawing turtle" to indicate the start of the drawing process.

        """
        print("drawing turtle")
        self.draw_body_head()
        self.draw_eyes()
        self.draw_legs()
        self.imager.save_image(kwargs.get("heic_image_path", "./turtle_image.heic"))


if __name__ == '__main__':
    tt = TestTurtle()
    tt.create_default_turtle()
