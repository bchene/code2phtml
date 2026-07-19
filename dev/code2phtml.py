import argparse
import json
import os
from pygments import highlight
from pygments.lexers import get_lexer_for_filename, TextLexer
from pygments.formatters import HtmlFormatter

def load_theme_for_extension(ext):
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config', 'themes.json')
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            themes = json.load(f)
        return themes.get(ext, themes.get('default', 'vs'))
    except Exception as e:
        print(f"Warning: Could not load themes.json. Using default theme. ({e})")
        return 'vs'

def main():
    parser = argparse.ArgumentParser(description="Convert source code to a printable HTML format with syntax highlighting.")
    parser.add_argument("file", help="Path to the source code file to convert.")
    args = parser.parse_args()

    input_file = args.file
    if not os.path.isfile(input_file):
        print(f"Error: File '{input_file}' not found.")
        return

    # Create export directory if it doesn't exist
    export_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'export')
    os.makedirs(export_dir, exist_ok=True)

    # Determine extension and theme
    _, ext = os.path.splitext(input_file)
    theme = load_theme_for_extension(ext)

    # Read code
    with open(input_file, 'r', encoding='utf-8') as f:
        code = f.read()

    # Determine lexer automatically
    try:
        lexer = get_lexer_for_filename(input_file)
    except Exception:
        lexer = TextLexer()

    # Generate CSS
    formatter = HtmlFormatter(style=theme, linenos='inline')
    css = formatter.get_style_defs('.highlight')
    css += """
pre { 
    white-space: pre-wrap !important;
    white-space: -moz-pre-wrap !important;
    white-space: -pre-wrap !important;
    white-space: -o-pre-wrap !important;
    word-wrap: break-word !important;
    font-family: 'Courier New', Courier, monospace; 
    font-size: 13px; 
    line-height: 1.5;
}
body { margin: 40px; font-family: Arial, sans-serif; background-color: white; }
.highlight { padding: 15px; border: 1px solid #ddd; border-radius: 4px; }
h2 { color: #333; font-family: Arial, sans-serif; border-bottom: 2px solid #333; padding-bottom: 5px;}
.lineno { color: #999; margin-right: 15px; border-right: 1px solid #ddd; padding-right: 10px; }
@media print {
    body { margin: 0; }
    .highlight { border: none; }
}
    """

    # Generate HTML
    html_code = highlight(code, lexer, formatter)
    
    filename_only = os.path.basename(input_file)
    full_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{filename_only} - Print</title>
<style>
{css}
</style>
</head>
<body>
<h2>Fichier : {filename_only}</h2>
{html_code}
</body>
</html>"""

    # Write output
    out_filename = f"{os.path.splitext(filename_only)[0]}_2p.html"
    out_path = os.path.join(export_dir, out_filename)
    
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
        
    print(f"Success! HTML file generated at: {out_path}")

if __name__ == "__main__":
    main()
