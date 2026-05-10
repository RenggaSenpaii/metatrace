from docx import Document


def extract_docx_metadata(path):

    document = Document(
        path
    )

    properties = document.core_properties

    results = [

        {
            "tag": "Author",
            "value": str(properties.author)
        },

        {
            "tag": "Last Modified By",
            "value": str(properties.last_modified_by)
        },

        {
            "tag": "Company",
            "value": str(properties.category)
        },

        {
            "tag": "Created",
            "value": str(properties.created)
        },

        {
            "tag": "Modified",
            "value": str(properties.modified)
        },

        {
            "tag": "Title",
            "value": str(properties.title)
        }
    ]

    return results