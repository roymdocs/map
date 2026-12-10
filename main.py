"""PyScript browser interface for Amit's GeoCode Finder."""

from pyscript import web, when
from python.digipin import encode as digipin_encode, format_display
from python.pluscode import encode as pluscode_encode, shorten as pluscode_shorten


def set_status(message, is_error=False):
    status = web.page["status"]
    status.innerText = message
    status.classList.remove("error", "ready")
    status.classList.add("error" if is_error else "ready")


def calculate(latitude, longitude):
    digipin_raw = digipin_encode(latitude, longitude)
    plus_full = pluscode_encode(latitude, longitude, 10)
    plus_short = pluscode_shorten(plus_full, latitude, longitude)
    return digipin_raw, plus_full, plus_short


@when("click", "#calculate-button")
def calculate_clicked(event):
    try:
        lat_text = web.page["latitude"].value.strip()
        lon_text = web.page["longitude"].value.strip()
        if not lat_text or not lon_text:
            raise ValueError("Please enter both latitude and longitude.")

        latitude = float(lat_text)
        longitude = float(lon_text)

        if not -90 <= latitude <= 90:
            raise ValueError("Latitude must be between -90 and +90.")
        if not -180 <= longitude <= 180:
            raise ValueError("Longitude must be between -180 and +180.")

        digipin_raw, plus_full, plus_short = calculate(latitude, longitude)

        web.page["digipin"].innerText = format_display(digipin_raw)
        web.page["digipin-raw"].innerText = digipin_raw
        web.page["pluscode-full"].innerText = plus_full
        web.page["pluscode-short"].innerText = plus_short
        web.page["coordinate-summary"].innerText = f"{latitude:.7f}, {longitude:.7f}"
        web.page["map-link"].href = (
            "https://www.google.com/maps?q=" + str(latitude) + "," + str(longitude)
        )
        web.page["results"].hidden = False
        set_status("Calculation complete. Both codes were generated in your browser.")
    except Exception as error:
        web.page["results"].hidden = True
        set_status(str(error), True)


@when("click", "#sample-button")
def load_sample(event):
    web.page["latitude"].value = "9.8932350"
    web.page["longitude"].value = "76.8392972"
    calculate_clicked(event)


@when("click", "#clear-button")
def clear_form(event):
    web.page["latitude"].value = ""
    web.page["longitude"].value = ""
    web.page["results"].hidden = True
    set_status("Enter coordinates to begin.")


# Recalculate the preloaded Cheenikkuzhi example on startup.
try:
    calculate_clicked(None)
except Exception:
    set_status("Ready. Enter coordinates and select Find digital address.")
