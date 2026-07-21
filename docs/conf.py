# Sphinx configuration — Sandbox Builder documentation portfolio
project = "Sandbox Builder"
copyright = "2026, Ryan Howard"
author = "Ryan Howard"
release = "0.1"

extensions = []

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "furo"
html_title = "Sandbox Builder Docs"
html_theme_options = {
    "light_css_variables": {
        "font-stack": "system-ui, Segoe UI, sans-serif",
    },
}

html_static_path = ["_static"]
