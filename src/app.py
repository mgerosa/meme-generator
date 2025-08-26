import certifi
import random
import os
import requests
from flask import Flask, render_template, abort, request
from MemeEngine import MemeEngine
from QuoteEngine import Ingestor

app = Flask(__name__)

meme = MemeEngine("./src/static")


def setup():
    """ Load all resources """

    quote_files = ['./src/_data/DogQuotes/DogQuotesTXT.txt',
                   './src/_data/DogQuotes/DogQuotesDOCX.docx',
                   './src/_data/DogQuotes/DogQuotesPDF.pdf',
                   './src/_data/DogQuotes/DogQuotesCSV.csv']

    quotes = []
    for quote_file in quote_files:
        quotes.extend(Ingestor.parse(quote_file))

    images_path = "./src/_data/photos/dog/"

    imgs = None
    for root, dirs, files in os.walk(images_path):
        imgs = [os.path.join(images_path, name) for name in files]

    return quotes, imgs


quotes, imgs = setup()


@app.route('/')
def meme_rand():
    """ Generate a random meme """

    img = random.choice(imgs)
    quote = random.choice(quotes)
    path = meme.make_meme(img, quote.body, quote.author)
    return render_template('meme.html', path=path, mode='random')


@app.route('/create', methods=['GET'])
def meme_form():
    """ User input for meme information """
    return render_template('meme_form.html', mode='creator')


@app.route('/create', methods=['POST'])
def meme_post():
    """ Create a user defined meme """

    try:
        image_url = request.form.get('image_url')
        response = requests.get(image_url, certifi.where())
        response.raise_for_status()

        image_name = _get_image_name(response)
        image_path = f"./src/static/{image_name}"
        with open(image_path, 'wb') as file:
            file.write(response.content)
    except Exception:
        return render_template('error.html', message=f"Failed to fetch image from URL: {image_url}.")

    body = request.form.get('body')
    author = request.form.get('author')
    try:
        path = meme.make_meme(image_path, body, author)
        os.remove(image_path)
        return render_template('meme.html', path=path)
    except Exception:
        return render_template('error.html', message="Failed to create meme. Image file may be invalid or may not "
                               "have been retrieved or processed correctly.")


def _get_image_name(response):
    """ Extract image name from response headers """
    return response.headers['Content-Disposition'].split('filename=')[-1].strip('"')


if __name__ == "__main__":
    app.run()
