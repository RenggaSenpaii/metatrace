from pypdf import PdfReader


def extract_pdf_metadata(path):

    reader = PdfReader(
        path
    )

    metadata = reader.metadata

    results = []

    if metadata:

        for key, value in metadata.items():

            results.append({

                "tag": str(key),
                "value": str(value)
            })

    return results