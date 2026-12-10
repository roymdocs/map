# Amit's GeoCode Finder

A small Plus Two learning project that converts latitude/longitude into:
- India Post DIGIPIN
- Google Plus Code (Open Location Code)

The website uses **Python in the browser** through PyScript. It can be hosted on GitHub Pages without Flask, Django, or a paid server.

## Included files

```text
amit-geocode-finder/
├── index.html
├── pyscript.json
├── css/style.css
├── main.py
├── python/
│   ├── __init__.py
│   ├── digipin.py
│   └── pluscode.py
├── tests/test_coordinates.py
├── requirements.txt
└── README.md
```

## 1. Run the website locally

1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Extract this project folder.
3. Open a terminal inside the project folder.
4. Start a local web server:

   ```bash
   python -m http.server 8000
   ```

5. Open http://localhost:8000 in a browser.
6. Allow the page a little time to load PyScript and the `openlocationcode` package. Internet access is required on first load.

Do not open `index.html` by double-clicking it. PyScript needs the page to be served over HTTP.

## 2. Run the Python tests

The tests run on a normal Python installation:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The Cheenikkuzhi test should return the continuous DIGIPIN:

```text
MC6P74P7C8
```

The app displays the code in the current India Post 3-4-3 readable grouping:

```text
MC6 P74P 7C8
```

The originally supplied form `MC6-P74-P7C8` is accepted as an input format by the normalizer, but the current specification's system form is continuous and its optional display grouping is 3-4-3.

## 3. Publish on GitHub Pages

1. Sign in at https://github.com/
2. Create a **Public** repository named `amit-geocode-finder`.
3. Upload the contents of this folder. `index.html` must be at the repository root.
4. Open **Settings → Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**.
6. Select branch `main` and folder `/ (root)`.
7. Save and wait for the deployment to complete.

The site URL will look like:

```text
https://YOUR-GITHUB-USERNAME.github.io/amit-geocode-finder/
```

## 4. How the DIGIPIN algorithm works

The current India Post specification defines:
- Latitude bounds: 2.5° to 38.5° N
- Longitude bounds: 63.5° to 99.5° E
- Ten hierarchical levels
- A 4 × 4 labelled grid reused at every level

The grid used in `python/digipin.py`, from north to south and west to east, is:

```text
F  C  9  8
J  3  2  7
K  4  5  6
L  M  P  T
```

At each level, the program finds the row and column containing the coordinate, appends the corresponding grid character, then narrows the bounding rectangle to that cell.

The decoder performs the reverse operation and returns the centre of the encoded cell.

## 5. How Plus Codes work

The Plus Code module uses Google's open-source `openlocationcode` Python package. It calculates:
- A full Plus Code at 10 significant characters
- A shortened Plus Code relative to the supplied coordinate

The package is listed in `pyscript.json` for the browser version and `requirements.txt` for local Python testing.

## 6. Known sample

| Field | Value |
|---|---|
| Location | Cheenikkuzhi വീട് |
| Latitude | 9.8932350 |
| Longitude | 76.8392972 |
| DIGIPIN (continuous) | MC6P74P7C8 |
| DIGIPIN supplied display | MC6-P74-P7C8 |
| Plus Code supplied | VRVQ+7PV |

The browser application calculates the Plus Code from the entered coordinates. Compare its full and shortened outputs with the supplied sample and Google's official Plus Code service before treating the sample as a verified test.

## 7. Project limitations and notes

- DIGIPIN is limited to the official India Post bounding box; Plus Codes are global.
- A DIGIPIN decode returns the centre of its approximately 4 m × 4 m cell, not the exact original GPS reading.
- The page needs internet access to download PyScript and the Python package on initial load.
- No latitude/longitude is sent to a custom server by this application; calculations are performed in the browser.
- This is an educational project, not an official India Post or Google product.

## 8. Official references

- India Post DIGIPIN: https://www.indiapost.gov.in/digipin
- India Post technical specification: https://github.com/INDIAPOST-gov/digipin/blob/main/docs/DIGIPIN_Technical_Document.md
- Google Open Location Code: https://github.com/google/open-location-code
- PyScript getting started: https://docs.pyscript.net/2026.1.1/beginning-pyscript/
- GitHub Pages: https://docs.github.com/en/pages

## Learning outcomes

Amit should be able to explain:
1. What latitude and longitude represent.
2. Why a bounding box is needed.
3. How a 4 × 4 grid is repeatedly subdivided.
4. Why ten characters represent a much smaller area than one character.
5. How an open-source Python package is reused.
6. How a Python application can run in a browser using PyScript.
7. How a static website is deployed using GitHub Pages.
