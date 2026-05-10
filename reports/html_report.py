import html


def export_metadata_report(
    filename,
    metadata,
    gps
):

    content = """
<!DOCTYPE html>
<html>

<head>

<title>MetaTrace Report</title>

<style>

body {

    background: #020617;
    color: white;
    font-family: Arial;
    padding: 30px;
}

h1 {

    color: #38bdf8;
}

.card {

    background: #111827;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 20px;
}

table {

    width: 100%;
    border-collapse: collapse;
}

th, td {

    border: 1px solid #334155;
    padding: 10px;
    text-align: left;
    vertical-align: top;
}

th {

    background: #1e293b;
}

tr:nth-child(even) {

    background: #0f172a;
}

.tag {

    color: #38bdf8;
    width: 30%;
}

.value {

    color: white;
    word-break: break-word;
}

.gps {

    color: #22c55e;
}

</style>

</head>

<body>

<h1>MetaTrace EXIF Report</h1>
"""

    if gps:

        content += f"""

<div class="card">

<h2 class="gps">GPS Information</h2>

<p><b>Latitude:</b> {html.escape(gps['latitude'])}</p>
<p><b>Longitude:</b> {html.escape(gps['longitude'])}</p>

</div>
"""

    content += """

<div class="card">

<h2>Metadata</h2>

<table>

<tr>
<th>Tag</th>
<th>Value</th>
</tr>
"""

    for item in metadata:

        content += f"""

<tr>
<td class="tag">{html.escape(item['tag'])}</td>
<td class="value">{html.escape(item['value'])}</td>
</tr>
"""

    content += """

</table>

</div>

</body>
</html>
"""

    with open(filename, "w") as file:

        file.write(content)