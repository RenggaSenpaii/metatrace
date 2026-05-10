from setuptools import setup


setup(
    name="metatrace",
    version="1.0",
    py_modules=["cli"],
    install_requires=[
        "pillow",
        "exifread",
        "rich",
        "typer"
    ]
)