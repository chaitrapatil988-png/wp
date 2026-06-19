import re

with open('style.css', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update nav-logo-img height
content = re.sub(
    r'\.nav-logo-img \{\s*height: 80px;',
    '.nav-logo-img {\n  height: 40px;',
    content
)
content = re.sub(
    r'\.nav-logo-img \{ height: 55px !important; \}',
    '.nav-logo-img { height: 35px !important; }',
    content
)
content = re.sub(
    r'\.nav-logo-img \{ height: 45px !important; \}',
    '.nav-logo-img { height: 30px !important; }',
    content
)

# 2. Add white-space: nowrap to nav links and actions
content = re.sub(
    r'\.nav-links > li > a \{\n(.*?)\}?',
    r'.nav-links > li > a {\n\1  white-space: nowrap;\n}',
    content,
    flags=re.DOTALL | re.MULTILINE
)

# Fix nav actions
content = re.sub(
    r'\.nav-login \{\n(.*?)\}?',
    r'.nav-login {\n\1  white-space: nowrap;\n}',
    content,
    flags=re.DOTALL | re.MULTILINE
)
content = re.sub(
    r'\.nav-cta \{\n(.*?)\}?',
    r'.nav-cta {\n\1  white-space: nowrap;\n}',
    content,
    flags=re.DOTALL | re.MULTILINE
)

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(content)
print("Fixed logo size and link wrapping.")
