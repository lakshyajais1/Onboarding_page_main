import re

with open('src/index.css', 'r') as f:
    css = f.read()

replacements = [
    (r'\.topnav \{\n(.*?)padding: 20px 40px;', r'.topnav {\n\1padding: 8px 24px;'),
    (r'\.main \{\n(.*?)padding: 48px 72px 120px;', r'.main {\n\1padding: 16px 32px 60px;'),
    (r'\.main--split \{\n(.*?)gap: 40px;', r'.main--split {\n\1gap: 16px;'),
    (r'\.topbar \{\n(.*?)margin-bottom: 36px;', r'.topbar {\n\1margin-bottom: 16px;'),
    (r'\.page-h \{\n(.*?)margin-bottom: 40px;\n(.*?)padding-bottom: 28px;', r'.page-h {\n\1margin-bottom: 16px;\n\2padding-bottom: 12px;'),
    (r'\.page-h h1 \{\n(.*?)font-size: clamp\(36px, 4\.8vw, 56px\);\n(.*?)margin-bottom: 14px;', r'.page-h h1 {\n\1font-size: clamp(24px, 3vw, 36px);\n\2margin-bottom: 6px;'),
    (r'\.page-h p \{\n(.*?)font-size: 16px;', r'.page-h p {\n\1font-size: 14px;'),
    (r'\.sec-row \{\n(.*?)gap: 18px;\n(.*?)margin-bottom: 18px;', r'.sec-row {\n\1gap: 8px;\n\2margin-bottom: 8px;'),
    (r'\.sec \{\n(.*?)padding: 22px 28px;\n(.*?)margin-bottom: 18px;', r'.sec {\n\1padding: 12px 16px;\n\2margin-bottom: 8px;'),
    (r'\.sec-h \{\n(.*?)margin-bottom: 18px;', r'.sec-h {\n\1margin-bottom: 8px;'),
    (r'\.chip-group \{\n(.*?)margin-bottom: 18px;', r'.chip-group {\n\1margin-bottom: 8px;'),
    (r'\.field \{\n(.*?)margin-bottom: 20px;', r'.field {\n\1margin-bottom: 10px;'),
    (r'\.input, \.select, \.textarea \{\n(.*?)padding: 14px 16px;', r'.input, .select, .textarea {\n\1padding: 8px 12px;'),
    (r'\.btn \{\n(.*?)padding: 10px 14px;', r'.btn {\n\1padding: 6px 10px;'),
]

for pattern, repl in replacements:
    css = re.sub(pattern, repl, css, flags=re.DOTALL)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Spacing reduced.")
