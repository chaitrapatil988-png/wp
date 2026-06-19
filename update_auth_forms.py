import re

# Update login.html
with open('login.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure validation.js is included
if 'validation.js' not in content:
    content = content.replace('</body>', '<script src="validation.js"></script>\n</body>')

# Update inputs with data-val
content = content.replace('id="loginEmail"', 'id="loginEmail" data-val="email"')
content = content.replace('id="loginPass"', 'id="loginPass" data-val="password"')

# Remove old validation script block in login.html
content = re.sub(r'<script>\s*function handleLogin\(e\).*?</script>', '', content, flags=re.DOTALL)

# Update form tag
content = content.replace('onsubmit="handleLogin(event)"', 'onsubmit="handleValidatedSubmit(event, \'dashboard.html\')"')

with open('login.html', 'w', encoding='utf-8') as f:
    f.write(content)


# Update register.html
with open('register.html', 'r', encoding='utf-8') as f:
    content = f.read()

if 'validation.js' not in content:
    content = content.replace('</body>', '<script src="validation.js"></script>\n</body>')

# Let's see what inputs exist in register.html
# We'll use regex to add data-val where needed, or just rewrite the form inputs
# We need to add a Phone Number field explicitly.
content = content.replace(
    '<label>First Name</label>\n          <input type="text" placeholder="John" required />',
    '<label>First Name</label>\n          <input type="text" data-val="name" placeholder="John" required />'
)
content = content.replace(
    '<label>Last Name</label>\n          <input type="text" placeholder="Doe" required />',
    '<label>Last Name</label>\n          <input type="text" data-val="name" placeholder="Doe" required />'
)
content = content.replace(
    '<label>Email Address</label>\n          <input type="email" placeholder="you@email.com" required />',
    '<label>Email Address</label>\n          <input type="text" data-val="email" placeholder="you@email.com" required />'
)
content = content.replace(
    '<label>Password</label>\n          <input type="password" placeholder="••••••••" required />',
    '<label>Password</label>\n          <input type="password" data-val="password" placeholder="••••••••" required />'
)
content = content.replace(
    '<label>Confirm Password</label>\n          <input type="password" placeholder="••••••••" required />',
    '<label>Confirm Password</label>\n          <input type="password" data-val="password" placeholder="••••••••" required />'
)

# Insert Phone Number field
if 'Phone Number' not in content:
    phone_field = """        <div class="form-group" style="position:relative;">
          <label>Phone Number</label>
          <input type="text" data-val="number" placeholder="1234567890" required />
        </div>
"""
    content = content.replace(
        '<div class="form-group" style="position:relative;">\n          <label>Email Address</label>',
        phone_field + '        <div class="form-group" style="position:relative;">\n          <label>Email Address</label>'
    )

content = content.replace('<form>', '<form onsubmit="handleValidatedSubmit(event, \'login.html\')">')
content = content.replace('<form action="login.html">', '<form onsubmit="handleValidatedSubmit(event, \'login.html\')">')
content = content.replace('<form id="registerForm">', '<form onsubmit="handleValidatedSubmit(event, \'login.html\')">')
# fallback in case form has no action
content = re.sub(r'<form\b[^>]*>', r'<form onsubmit="handleValidatedSubmit(event, \'login.html\')">', content, count=1)

with open('register.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated login and register forms")
