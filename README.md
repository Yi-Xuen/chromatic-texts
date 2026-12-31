# Chromatic Alphabet

Letters set a few pixels tall, coloured the way screens colour small text, then enlarged until the colour becomes the picture.

Inspired by the FF Franziska specimen poster from FontFont.

Live page: https://yi-xuen.github.io/chromatic-texts/

## Views

- **Alphabet**: one letter as a poster, with all 26 below it.
- **Type**: renders whatever you type.

Moving the mouse nudges the letters across the pixel grid, which changes their colours. On a phone, tilting does the same. iPhones ask for permission first: tap **Tilt**.

The controls change the typeface (or load your own font file), colours and rendering. Settings are kept in the address, so **Copy link** shares exactly what you see. Fonts you load yourself stay in your browser and are not part of the link.

## How it works

1. Each letter is set at about 13 px. Red, green and blue each sample their own third of every pixel, as subpixel text rendering does.
2. That tiny image is enlarged with a bicubic filter in a WebGL 2 shader.
3. Levels push the darks to black and the lights to paper, and the colour settings are applied.

Set **Enlarge as** to **Pixels** to see the tiny image itself.

## Run it

No build step. Serve the folder and open it:

```bash
python3 -m http.server 4173
```

`python3 bundle.py` packs the page and fonts into a single `chromatic-alphabet.html` that opens without a server.

## Fonts

Bundled fonts are open source; their licences are in [`fonts/licenses`](fonts/licenses).
