import os
from PIL import Image, ImageDraw, ImageFont

class CustomImageGenerator:
    """
    A class to generate custom images with text overlays.
    """

    def __init__(self, output_dir="output"):
        """
        Initialize the CustomImageGenerator.

        Args:
            output_dir (str): Directory to save generated images. Defaults to "output".
        """
        self.output_dir = output_dir
        self._create_output_dir()

    def _create_output_dir(self):
        """
        Create the output directory if it doesn't exist.
        """
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_image(self, text, filename, width=800, height=600, background_color=(255, 255, 255), text_color=(0, 0, 0), font_size=40, font_path=None):
        """
        Generate a custom image with the given text.

        Args:
            text (str): Text to overlay on the image.
            filename (str): Name of the output file (without extension).
            width (int): Width of the image. Defaults to 800.
            height (int): Height of the image. Defaults to 600.
            background_color (tuple): RGB tuple for background color. Defaults to white.
            text_color (tuple): RGB tuple for text color. Defaults to black.
            font_size (int): Font size for the text. Defaults to 40.
            font_path (str): Path to a custom font file. Defaults to None (uses system font).

        Raises:
            FileNotFoundError: If the custom font file is not found.
        """
        try:
            # Create a new image with the specified background color
            image = Image.new("RGB", (width, height), background_color)
            draw = ImageDraw.Draw(image)

            # Load the font
            if font_path:
                if not os.path.exists(font_path):
                    raise FileNotFoundError(f"Font file not found: {font_path}")
                font = ImageFont.truetype(font_path, font_size)
            else:
                font = ImageFont.load_default()

            # Calculate text position for centering
            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            x = (width - text_width) / 2
            y = (height - text_height) / 2

            # Draw the text on the image
            draw.text((x, y), text, fill=text_color, font=font)

            # Save the image
            output_path = os.path.join(self.output_dir, f"{filename}.png")
            image.save(output_path)
            print(f"Image saved to {output_path}")

        except Exception as e:
            print(f"Error generating image: {e}")

if __name__ == "__main__":
    generator = CustomImageGenerator()
    generator.generate_image(
        text="Hello, World!",
        filename="example_image",
        width=800,
        height=600,
        background_color=(255, 255, 255),
        text_color=(0, 0, 0),
        font_size=40,
        # font_path="path/to/custom/font.ttf"  # Uncomment to use a custom font
    )