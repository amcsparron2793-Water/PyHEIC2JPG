from PIL import Image, ImageDraw
import pillow_heif

# Create a blank image with white background
image_size = (500, 500)
image = Image.new("RGB", image_size, "white")
draw = ImageDraw.Draw(image)

# Draw a cartoon-like turtle (basic shapes for simplicity)
# Main body - a green ellipse
draw.ellipse([150, 200, 350, 400], fill="green", outline="black", width=3)

# Head - a circle
draw.ellipse([180, 120, 280, 220], fill="green", outline="black", width=3)

# Eyes - two small white circles
draw.ellipse([200, 150, 220, 170], fill="white", outline="black", width=1)
draw.ellipse([240, 150, 260, 170], fill="white", outline="black", width=1)

# Pupils - two smaller black circles
draw.ellipse([210, 160, 215, 165], fill="black")
draw.ellipse([250, 160, 255, 165], fill="black")

# Smile - an arc
draw.arc([190, 170, 270, 210], start=0, end=180, fill="black", width=2)

# Legs - four green ellipses
draw.ellipse([100, 260, 150, 310], fill="green", outline="black", width=2)
draw.ellipse([350, 260, 400, 310], fill="green", outline="black", width=2)
draw.ellipse([170, 400, 220, 450], fill="green", outline="black", width=2)
draw.ellipse([280, 400, 330, 450], fill="green", outline="black", width=2)

# Save the image as .HEIC using pillow-heif
heic_image_path = "turtle_image.heic"
heif_file = pillow_heif.from_pillow(image)
heif_file.save(heic_image_path)

print(f"Image saved as {heic_image_path}")
