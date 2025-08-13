import os
import random
from typing import Tuple
from PIL import Image, ImageDraw, ImageFont


class MemeEngine:
    """An engine to generate memes."""

    quote_font_size = 35
    author_font_size = 30

    # Define the vertical and horizontal shifts for the author text
    # These shifts ensure that the author text is positioned below
    # the quote text and is indented.
    horizontal_shift = 40
    vertical_shift = 30

    rgb_white = (255, 255, 255)

    def __init__(self, output_dir: str):
        """Create a meme engine.
        """
        self.output_dir = output_dir
        if os.path.exists(self.output_dir):
            # Clear the output directory
            for file in os.listdir(self.output_dir):
                os.remove(os.path.join(self.output_dir, file))
        else:
            # Create the output directory
            os.makedirs(self.output_dir)

    def make_meme(self, img_path: str, quote: str, author: str, width: int = 500) -> str:
        """Generate a meme.

        Args:
            img_path: The path to the original image.
            text: The text of the quote.
            author: The author of the quote.
            width: The width of the generated image.

        Returns: The path to the edited image.
        """
        img_name = img_path.split("/")[-1].split(".")[0]
        edited_img_name = f"{img_name}_with_quote.jpg"
        edited_img_path = f"{self.output_dir}/{edited_img_name}"

        # Limit the width to 500 pixels
        if (width > 500):
            width = 500

        with Image.open(img_path) as img:
            height = int(width * float(img.size[1]) / float(img.size[0]))
            img = img.resize((width, height))
            draw = ImageDraw.Draw(img)

            quote_font = self._get_font(
                font_size=self.quote_font_size)
            author_font = self._get_font(
                font_size=self.author_font_size)
            author = f" - {author}"

            x_quote, y_quote, x_author, y_author = self._get_origins(
                draw, quote, author, width, height, quote_font, author_font)

            # Overlay text onto image
            draw.text((x_quote, y_quote), quote,
                      font=quote_font, fill=self.rgb_white)
            draw.text((x_author, y_author), author,
                      font=author_font, fill=self.rgb_white)
            img.save(edited_img_path)

        return f"/static/{edited_img_name}"

    @staticmethod
    def _get_font(font_size: int) -> ImageFont.FreeTypeFont:
        """Get the font for the meme text.

        Args:
            font_size: The size of the font.

        Returns:
            An ImageFont object with the specified font size.
        """

        return ImageFont.truetype(font="./src/MemeEngine/RAGE.TTF", size=font_size)

    @staticmethod
    def _get_origins(draw: ImageDraw, quote_text: str, author_text: str,
                     width: int, height: int, quote_font: ImageFont.FreeTypeFont,
                     author_font: ImageFont.FreeTypeFont) -> Tuple[int, int, int, int]:
        """Calculate the starting positions for the quote and author text.

        Args:
            draw: The ImageDraw object.
            quote_text: The quote text.
            author_text: The author text.
            width: The width of the image.
            height: The height of the image.
            quote_font: The font for the quote text.
            author_font: The font for the author text.

        Returns:
            A tuple containing the x and y coordinates for the quote text 
            and the x and y coordinates for the author text.
        """

        # Calculate the bounding boxes for the quote and author text
        _, _, quote_length, quote_height = draw.textbbox(
            xy=(0, 0), text=quote_text, font=quote_font)
        _, _, author_length, author_height = draw.textbbox(
            xy=(0, 0), text=author_text, font=author_font)

        # Calculate the maximum width and height needed for the text
        max_text_length = max(
            quote_length, author_length + MemeEngine.horizontal_shift)
        text_height = quote_height + author_height + MemeEngine.vertical_shift

        if max_text_length > width or text_height > height:
            # If the text doesn't fit, position it at the top-left corner
            x, y = 0, 0
        else:
            # Calculate the x and y coordinates for the quote text and add some randomness
            x = random.randint(0, width - max_text_length)
            y = random.randint(0, height - text_height) + \
                MemeEngine.quote_font_size

        return x, y, x + MemeEngine.horizontal_shift, y + MemeEngine.vertical_shift
