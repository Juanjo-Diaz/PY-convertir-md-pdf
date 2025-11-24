import re
import os

def convert_md_to_html(md_content):
    html = """
<!DOCTYPE html>
<html lang="es"> /** Change to es for Spanish or en for English */
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>/** Add your title here */</title>
    <style>
        body { font-family: sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 20px; }
        img { max-width: 100%; height: auto; border: 1px solid #ddd; border-radius: 4px; padding: 5px; }
        h1, h2, h3 { color: #333; }
        code { background-color: #f4f4f4; padding: 2px 5px; border-radius: 3px; }
        blockquote { border-left: 4px solid #ccc; margin: 0; padding-left: 10px; color: #666; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
    </style>
</head>
<body>
"""
    
    lines = md_content.split('\n')
    in_list = False
    
    for line in lines:
        line = line.strip()
        
        # Headers
        if line.startswith('# '):
            html += f"<h1>{line[2:]}</h1>\n"
        elif line.startswith('## '):
            html += f"<h2>{line[3:]}</h2>\n"
        elif line.startswith('### '):
            html += f"<h3>{line[4:]}</h3>\n"
            
        # Images
        elif line.startswith('!['):
            # Match ![alt](url) or ![alt](url "title")
            match = re.search(r'!\[(.*?)\]\((.*?)(?:\s"(.*?)")?\)', line)
            if match:
                alt = match.group(1)
                src = match.group(2)
                title = match.group(3) if match.group(3) else ""
                html += f'<figure><img src="{src}" alt="{alt}" title="{title}"><figcaption>{alt}</figcaption></figure>\n'
                
        # Lists
        elif line.startswith('- '):
            if not in_list:
                html += "<ul>\n"
                in_list = True
            # Process bold/links inside list items
            content = line[2:]
            content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
            content = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', content)
            html += f"<li>{content}</li>\n"
        
        # Empty lines (end list)
        elif not line:
            if in_list:
                html += "</ul>\n"
                in_list = False
            html += "<br>\n"
            
        # Horizontal Rule
        elif line.startswith('---'):
            html += "<hr>\n"
            
        # Blockquote
        elif line.startswith('> '):
            html += f"<blockquote>{line[2:]}</blockquote>\n"
            
        # Paragraphs / Normal text
        else:
            if in_list:
                html += "</ul>\n"
                in_list = False
            
            # Bold
            line = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', line)
            # Code
            line = re.sub(r'`(.*?)`', r'<code>\1</code>', line)
            # Links
            line = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', line)
            
            html += f"<p>{line}</p>\n"

    if in_list:
        html += "</ul>\n"

    html += """
</body>
</html>
"""
    return html

input_file = '00-vistas_odoo19.md'
output_file = '00-vistas_odoo19.html'

with open(input_file, 'r', encoding='utf-8') as f:
    md_content = f.read()

html_content = convert_md_to_html(md_content)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Converted {input_file} to {output_file}")
