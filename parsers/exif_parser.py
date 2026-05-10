import exifread


def extract_metadata(path):

    with open(path, "rb") as image:

        tags = exifread.process_file(
            image
        )

    results = []

    for key, value in tags.items():

        results.append({

            "tag": str(key),
            "value": str(value)
        })

    return results


def extract_gps(path):

    with open(path, "rb") as image:

        tags = exifread.process_file(
            image
        )

    gps_latitude = tags.get("GPS GPSLatitude")
    gps_longitude = tags.get("GPS GPSLongitude")

    if not gps_latitude or not gps_longitude:

        return None

    return {

        "latitude": str(gps_latitude),
        "longitude": str(gps_longitude)
    }