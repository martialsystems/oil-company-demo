# Harrow Basin Energy

A website concept for a fictional integrated energy company, designed in the
style of a large corporate site. Built by Martial Systems LLC, operating as
Martial Web Studios.

Live: <https://martialsystems.github.io/oil-company-demo/>

The company, people, offices, phones, share quotation, and operating figures
are samples. Photographs are real and used under the licenses in
[CREDITS.md](CREDITS.md).

## Pages

- Home
- What we do, plus Upstream and Products (including gas and LNG)
- Sustainability
- Investors
- Newsroom
- Careers
- About and contact
- Photo credits

## Build

Static HTML, CSS, and a small navigation script. No framework, no tracking,
no chat widget.

```bash
python3 img.py    # rebuild img/ from originals held outside the repo
python3 build.py  # write the HTML pages, sitemap, and robots.txt
```

License: see [LICENSE](LICENSE). Photographs remain under their own licenses.
