import argparse
import os
from typing import Optional

import numpy as np
from PIL import Image
from tqdm import tqdm


class ImageGenerator:
    """Handles custom image generation based on user input."""

    def __init__(self, width: int, height: int, output_dir: str):
        """
        Initialize the image generator.

        Args:
            width (int): Width of the generated image
            height (int): Height of the generated image
            output_dir (str): Directory to save generated images
        """
        self.width = width
        self.height = height
        self.output_dir = output_dir
        self._ensure_output_dir()

    def _ensure_output_dir(self) -> None:
        """Create output directory if it doesn't exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def _get_user_input(self, prompt: str) -> Optional[str]:
        """Get user input with error handling."""
        while True:
            try:
                value = input(prompt).strip()
                if not value:
                    print("Input cannot be empty. Please try again.")
                    continue
                return value
            except KeyboardInterrupt:
                print("\nOperation cancelled by user.")
                return None

    def _get_color(self) -> tuple:
        """Get RGB color from user input."""
        while True:
            color_str = self._get_user_input(
                "Enter RGB color (e.g., 255,0,128): "
            )
            if color_str is None:
                return None

            try:
                r, g, b = map(int, color_str.split(","))
                if all(0 <= val <= 255 for val in (r, g, b)):
                    return (r, g, b)
                print("Color values must be between 0 and 255.")
            except ValueError:
                print("Invalid color format. Use comma-separated values (e.g., 255,0,128).")

    def _get_shape(self) -> Optional[str]:
        """Get shape type from user input."""
        while True:
            shape = self._get_user_input(
                "Enter shape type (circle, rectangle, or triangle): "
            ).lower()
            if shape is None:
                return None
            if shape in ["circle", "rectangle", "triangle"]:
                return shape
            print("Invalid shape. Choose from circle, rectangle, or triangle.")

    def generate_image(self) -> None:
        """Main method to generate custom image based on user input."""
        print("Custom Image Generator")
        print("-----------------------")

        # Get background color
        bg_color = self._get_color()
        if bg_color is None:
            return

        # Create blank image with background color
        img = Image.new("RGB", (self.width, self.height), bg_color)
        pixels = img.load()

        # Get shape details
        shape = self._get_shape()
        if shape is None:
            return

        shape_color = self._get_color()
        if shape_color is None:
            return

        # Draw shape based on user selection
        if shape == "circle":
            self._draw_circle(pixels, shape_color)
        elif shape == "rectangle":
            self._draw_rectangle(pixels, shape_color)
        elif shape == "triangle":
            self._draw_triangle(pixels, shape_color)

        # Save image
        filename = f"custom_image_{self.width}x{self.height}.png"
        filepath = os.path.join(self.output_dir, filename)
        img.save(filepath)
        print(f"\nImage saved to {filepath}")

    def _draw_circle(self, pixels, color: tuple) -> None:
        """Draw a circle in the center of the image."""
        radius = min(self.width, self.height) // 4
        center = (self.width // 2, self.height // 2)

        for x in tqdm(range(self.width), desc="Drawing circle"):
            for y in range(self.height):
                if (x - center[0]) ** 2 + (y - center[1]) ** 2 <= radius**2:
                    pixels[x, y] = color

    def _draw_rectangle(self, pixels, color: tuple) -> None:
        """Draw a rectangle in the center of the image."""
        rect_width = self.width // 2
        rect_height = self.height // 2
        start_x = (self.width - rect_width) // 2
        start_y = (self.height - rect_height) // 2
        end_x = start_x + rect_width
        end_y = start_y + rect_height

        for x in tqdm(range(start_x, end_x), desc="Drawing rectangle"):
            for y in range(start_y, end_y):
                pixels[x, y] = color

    def _draw_triangle(self, pixels, color: tuple) -> None:
        """Draw a triangle in the center of the image."""
        center_x = self.width // 2
        base_width = self.width // 2
        height = self.height // 2

        for x in tqdm(range(center_x - base_width, center_x + base_width), desc="Drawing triangle"):
            for y in range(self.height // 2):
                if abs(x - center_x) / base_width <= y / height:
                    pixels[x, self.height // 2 - y - 1] = color


def main() -> None:
    """Main function to handle command line arguments and start image generation."""
    parser = argparse.ArgumentParser(description="Custom Image Generator")
    parser.add_argument("--width", type=int, default=800, help="Image width")
    parser.add_argument("--height", type=int, default=600, help="Image height")
    parser.add_argument("--output_dir", type=str, default="output", help="Output directory")

    args = parser.parse_args()

    try:
        generator = ImageGenerator(args.width, args.height, args.output_dir)
        generator.generate_image()
    except Exception as e:
        print(f"An error occurred: {str(e)}")


if __name__ == "__main__":
    main()