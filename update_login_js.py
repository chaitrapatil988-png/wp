import re

with open('login.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_script = """          if (isValid) {
            window.location.href = 'dashboard.html';
          }"""

new_script = """          if (isValid) {
            // Extract name from email and save to localStorage
            const namePart = email.split('@')[0];
            const name = namePart.charAt(0).toUpperCase() + namePart.slice(1);
            localStorage.setItem('userEmail', email);
            localStorage.setItem('userName', name);
            window.location.href = 'dashboard.html';
          }"""

if old_script in content:
    content = content.replace(old_script, new_script)
    with open('login.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated login.html")
else:
    print("Could not find the target script block in login.html")
