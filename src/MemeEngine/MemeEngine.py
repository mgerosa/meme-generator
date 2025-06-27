import os
import random
import tempfile
from typing import Tuple
from PIL import Image, ImageDraw, ImageFont


class MemeEngine:
    """An engine to generate memes."""

    offset_x = 50
    offset_y = 50

    def __init__(self, output_dir: str):
        """Create a meme engine.

        Args:
          output_dir: The path to the folder where the edited image is saved.
        """
        self.output_dir = output_dir
        if not os.path.isdir(output_dir):
            os.mkdir(output_dir)
        self.font = "./src/MemeEngine/RAGE.TTF"

    def make_meme(self, img_path: str, text: str, author: str, width: int = 500) -> str:
        """Generate a meme.

        Args:
          img_path: The path to the original image.
          text: The text of the quote.
          author: The author of the quote.
          width: The width of the generated image.

        Returns: The path to the edited image.
        """
        img_name = img_path.split("/")[-1].split(".")[0]
        edited_img_path = f"{self.output_dir}/{img_name}_edited.jpg"
        # edited_img_path = tempfile.NamedTemporaryFile()

        with Image.open(img_path) as img:
            height = int(width * float(img.size[1]) / float(img.size[0]))
            img = img.resize((width, height))

            draw = ImageDraw.Draw(img)

            text_font = MemeEngine.get_font(font_size=35)
            author_font = MemeEngine.get_font(font_size=30)
            author = f" - {author}"

            x_text, y_text, x_author, y_author = MemeEngine.get_origins(
                draw, text, author, width, height, text_font, author_font)

            text_color = (0, 0, 0)  # Black color for text
            draw.text((x_text, y_text), text,
                      font=text_font, fill=text_color)
            draw.text((x_author, y_author), author,
                      font=author_font, fill=text_color)

            img.save(edited_img_path)

        return edited_img_path

    @staticmethod
    def get_font(font_size: int) -> ImageFont.FreeTypeFont:
        return ImageFont.truetype(font="./src/MemeEngine/RAGE.TTF", size=font_size)

    @staticmethod
    def get_origins(draw: ImageDraw, text: str, author: str, width: int,
                    height: int, text_font: ImageFont.ImageFont, author_font: ImageFont) -> Tuple[int, int, int, int]:

        left_text, top_text, right_text, bottom_text = draw.textbbox(
            xy=(0, 0), text=text, font=text_font)

        _, _, right_author, bottom_author = draw.textbbox(xy=(
            right_text + MemeEngine.offset_x, bottom_text + MemeEngine.offset_y), text=author, font=author_font)

        height_full_text = bottom_author - top_text
        width_full_text = max(right_author, right_text) - left_text

        # FIXME: this does not work when the width_full_text > width or height_full_text > height
        x = random.randint(0, width - width_full_text if width - width_full_text > 0 else 0)
        y = random.randint(0, height - height_full_text if width - width_full_text > 0 else 0)

        return x, y, x + MemeEngine.offset_x, y + MemeEngine.offset_y
