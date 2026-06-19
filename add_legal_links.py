import os
import glob
import re

legal_html_dark = """      <div class="footer-legal" style="display: flex; gap: 1rem; font-size: 0.8rem; justify-content: flex-end;">
        <a href="privacy.html" style="color:var(--mist, #F5EBEB); text-decoration:none; opacity:0.8; transition:opacity 0.2s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">Privacy Policy</a>
        <a href="terms.html" style="color:var(--mist, #F5EBEB); text-decoration:none; opacity:0.8; transition:opacity 0.2s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">Terms of Service</a>
      </div>"""

legal_html_light = """<div class="footer-legal" style="display: flex; justify-content: flex-end; gap: 1rem; font-size: 0.8rem; margin-top: 1rem; padding: 1rem; color: #8A8A8A; width: 100%;">
        <a href="privacy.html" style="color:inherit; text-decoration:none; opacity:0.8; transition:opacity 0.2s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">Privacy Policy</a>
        <a href="terms.html" style="color:inherit; text-decoration:none; opacity:0.8; transition:opacity 0.2s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">Terms of Service</a>
      </div>"""

for filepath in glob.glob("*.html"):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content

    if '<div class="footer-bottom">' in content:
        if 'class="footer-legal"' in content:
            continue
        
        # Replace the <div class="footer-copy">...</div> with itself + legal links
        content = re.sub(
            r'(<div class="footer-copy">.*?</div>)',
            r'\1\n' + legal_html_dark,
            content
        )
    elif 'dashboard.html' in filepath:
        if 'class="footer-legal"' in content:
            continue
        content = content.replace('</div><!-- /content -->', legal_html_light + '\n  </div><!-- /content -->')
    else:
        if 'class="footer-legal"' in content:
            continue
        # Insert before closing body for other files
        content = content.replace('</body>', legal_html_light + '\n</body>')

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
