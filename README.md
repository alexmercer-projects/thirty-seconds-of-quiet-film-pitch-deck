# Thirty Seconds of Quiet: a feature film pitch deck

**Concept demo by Alex Mercer. Fictional project, not client work.** The film, Corbel Lane Pictures, the writer and every character, place and figure in the deck are made up. No talent, director, financier or distributor is attached, and no numbers are real.

Live deck: https://alexmercerprojects.com/thirty-seconds-of-quiet-film-pitch-deck/
PDF: [Thirty-Seconds-of-Quiet-pitch-deck-DEMO.pdf](Thirty-Seconds-of-Quiet-pitch-deck-DEMO.pdf)

## What it is

A 16-slide pitch deck for a made-up romantic comedy feature: a sound editor has twelve days to record thirty seconds of silence in every room of her late mentor's Los Angeles house, and the estate-sale man emptying it will not stop talking. I wrote and designed it to show how I'd put a film pitch together, as a web page you can scroll or present full screen, and as a 16:9 PDF.

## Key features

- 16 slides: title, logline, premise, tone, three-act synopsis, the two leads, the supporting cast, the world, look and feel, sound approach, five trailer scenes, why now, audience, format and scale, a writer's note and a thank-you slide
- Tone described with dials and plain-language comparisons instead of real film titles or names
- Every illustration is hand-built SVG and CSS: the title scene, character cards, a floor plan of the house, a mood board and a waveform. No stock photos
- Format and budget tier clearly marked as illustrative: no budget figures, forecasts or box-office numbers
- Present mode (arrow keys, click to advance, Esc to leave) and a phone layout where each slide reflows into a readable card
- One source, two outputs: the same HTML prints to a 16-page 16:9 PDF with headless Chrome

## Rebuild

```sh
python3 tools/build.py      # assembles index.html from tools/slides_*.py
sh tools/make_pdf.sh        # prints the 16:9 PDF with headless Chrome
```

## Fonts and license

Fraunces, Bricolage Grotesque and DM Mono are bundled under the SIL Open Font License 1.1; see [fonts/LICENSE.txt](fonts/LICENSE.txt). Code is under the MIT License.
