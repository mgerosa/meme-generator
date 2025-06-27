import os
from docx import Document

from QuoteEngine import PDFIngestor
from QuoteEngine import TextIngestor
from QuoteEngine import Ingestor

from MemeEngine import MemeEngine

# ingestor = PDFIngestor()
ingestor = Ingestor()

# quotes = ingestor.parse(os.path.abspath(
# "src/_data/DogQuotes/DogQuotesPDF.pdf"))
# quotes = ingestor.parse(os.path.abspath(
#     "src/_data/DogQuotes/DogQuotesPDF.pdf"))

# [print(quote) for quote in quotes]

meme = MemeEngine('./tmp')
out_path = meme.make_meme(
    "./src/_data/photos/dog/xander_1.jpg", "Text", "Author")
print(out_path)
