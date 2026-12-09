import os
import sys

sys.path.insert(0, os.path.abspath(".."))
sys.path.insert(0, os.path.abspath("../lib"))

project = "Smart Greenhouse Monitor"
copyright = "2026, Daniel Bacovcin, Jan Rozik"
author = "Daniel Bacovcin, Jan Rozik"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
]

autodoc_mock_imports = ["machine", "neopixel", "framebuf", "utime", "uasyncio"]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]