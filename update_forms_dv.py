import re

def update_form(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'validation.js' not in content:
        content = content.replace('</body>', '<script src="validation.js"></script>\n</body>')

    # Add data-val
    content = re.sub(
        r'<input type="text" placeholder="Your name"([^>]*)>',
        r'<input type="text" data-val="name" placeholder="Your name"\1>',
        content
    )
    content = re.sub(
        r'<input type="text" placeholder="Full name"([^>]*)>',
        r'<input type="text" data-val="name" placeholder="Full name"\1>',
        content
    )
    content = re.sub(
        r'<input type="email" placeholder="you@email.com"([^>]*)>',
        r'<input type="email" data-val="email" placeholder="you@email.com"\1>',
        content
    )
    content = re.sub(
        r'<input type="tel" placeholder="\+91 98xxx xxxxx"([^>]*)>',
        r'<input type="tel" data-val="number" placeholder="+91 98xxx xxxxx"\1>',
        content
    )

    # Make button use validation
    if 'donate.html' in filename:
        content = re.sub(
            r'<button class="donate-btn"(.*?)>Complete Donation</button>',
            r'<button type="button" class="donate-btn" onclick="handleValidatedSubmit(event, \'404.html\')">Complete Donation</button>',
            content,
            flags=re.DOTALL
        )
    elif 'volunteer.html' in filename:
        content = re.sub(
            r'<button onclick="event.preventDefault\(\); alert\([^\)]+\)"([^>]*)>Submit Application →</button>',
            r'<button type="button" onclick="handleValidatedSubmit(event, \'404.html\')"\1>Submit Application →</button>',
            content,
            flags=re.DOTALL
        )

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

update_form('donate.html')
update_form('volunteer.html')
print("Updated donate and volunteer forms")
