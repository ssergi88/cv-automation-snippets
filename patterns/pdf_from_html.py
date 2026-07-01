"""Generar PDF desde HTML con WeasyPrint."""
from weasyprint import HTML


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <style>
        body { font-family: system-ui, sans-serif; padding: 2rem; }
        h1 { color: #1a1a2e; }
    </style>
</head>
<body>
    <h1>{{ title }}</h1>
    {{ content }}
</body>
</html>
"""


def render_pdf(title: str, content: str, output_path: str = "output.pdf"):
    html_str = HTML_TEMPLATE.replace("{{ title }}", title).replace("{{ content }}", content)
    HTML(string=html_str).write_pdf(output_path)
    return output_path


# Uso:
# render_pdf("Informe Mensual", "<p>Datos del informe aquí...</p>")
