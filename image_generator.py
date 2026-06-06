import os
from PIL import Image, ImageDraw, ImageFont

class ImageGenerator:
    def __init__(self, output_dir="output"):
        """
        Initialize the ImageGenerator with an output directory.

        Args:
            output_dir (str): Directory to save generated images. Defaults to "output".
        """
        self.output_dir = output_dir
        self.ensure_output_dir_exists()

    def ensure_output_dir_exists(self):
        """Ensure the output directory exists, create it if not."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_image(self, text, filename, width=800, height=400, bg_color=(255, 255, 255), text_color=(0, 0, 0), font_size=40):
        """
        Generate a custom image with the given text.

        Args:
            text (str): Text to display on the image.
            filename (str): Name of the output file (without extension).
            width (int): Width of the image. Defaults to 800.
            height (int): Height of the image. Defaults to 400.
            bg_color (tuple): Background color in RGB format. Defaults to white.
            text_color (tuple): Text color in RGB format. Defaults to black.
            font_size (int): Font size of the text. Defaults to 40.

        Returns:
            str: Full path to the generated image file.
        """
        try:
            # Create a new image with the specified background color
            image = Image.new("RGB", (width, height), bg_color)
            draw = ImageDraw.Draw(image)

            # Load a default font (adjust path as needed for your system)
            font_path = self.get_default_font()
            font = ImageFont.truetype(font_path, font_size)

            # Calculate text position for centering
            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width, text_height = text_bbox[2] - text_bbox[0], text_bbox[3] - text_bbox[1]
            x = (width - text_width) / 2
            y = (height - text_height) / 2

            # Draw the text on the image
            draw.text((x, y), text, fill=text_color, font=font)

            # Save the image
            output_path = os.path.join(self.output_dir, f"{filename}.png")
            image.save(output_path)
            return output_path

        except Exception as e:
            print(f"Error generating image: {e}")
            return None

    def get_default_font(self):
        """
        Get the path to a default font. This method can be overridden to use a custom font.

        Returns:
            str: Path to the default font file.
        """
        # Use a default font available on most systems
        return "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Example usage
if __name__ == "__main__":
    generator = ImageGenerator()
    image_path = generator.generate_image("Hello, World!", "example_image")
    if image_path:
        print(f"Image generated successfully at {image_path}")