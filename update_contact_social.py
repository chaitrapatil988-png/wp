import re

with open('contact.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_socials = """        <a href="404.html" style="display:flex; align-items:center; gap:1rem; padding:1rem; background:var(--white); color:var(--soil); text-decoration:none; border-radius:4px; transition:transform 0.2s; box-shadow:0 4px 10px rgba(0,0,0,0.02);" onmouseover="this.style.transform='translateX(10px)'" onmouseout="this.style.transform='translateX(0)'">
          <span style="font-size:1.5rem;">👍</span>
          <span style="font-weight:600;">Facebook (SocialWelfareFoundation)</span>
        </a>
        <a href="404.html" style="display:flex; align-items:center; gap:1rem; padding:1rem; background:var(--white); color:var(--soil); text-decoration:none; border-radius:4px; transition:transform 0.2s; box-shadow:0 4px 10px rgba(0,0,0,0.02);" onmouseover="this.style.transform='translateX(10px)'" onmouseout="this.style.transform='translateX(0)'">
          <span style="font-size:1.5rem;">📸</span>
          <span style="font-weight:600;">Instagram (@socialwelfare)</span>
        </a>
        <a href="404.html" style="display:flex; align-items:center; gap:1rem; padding:1rem; background:var(--white); color:var(--soil); text-decoration:none; border-radius:4px; transition:transform 0.2s; box-shadow:0 4px 10px rgba(0,0,0,0.02);" onmouseover="this.style.transform='translateX(10px)'" onmouseout="this.style.transform='translateX(0)'">
          <span style="font-size:1.5rem;">🐦</span>
          <span style="font-weight:600;">Twitter/X (@SocialWelfare)</span>
        </a>
        <a href="404.html" style="display:flex; align-items:center; gap:1rem; padding:1rem; background:var(--white); color:var(--soil); text-decoration:none; border-radius:4px; transition:transform 0.2s; box-shadow:0 4px 10px rgba(0,0,0,0.02);" onmouseover="this.style.transform='translateX(10px)'" onmouseout="this.style.transform='translateX(0)'">
          <span style="font-size:1.5rem;">💼</span>
          <span style="font-weight:600;">LinkedIn (Social Welfare NGO)</span>
        </a>
        <a href="404.html" style="display:flex; align-items:center; gap:1rem; padding:1rem; background:var(--white); color:var(--soil); text-decoration:none; border-radius:4px; transition:transform 0.2s; box-shadow:0 4px 10px rgba(0,0,0,0.02);" onmouseover="this.style.transform='translateX(10px)'" onmouseout="this.style.transform='translateX(0)'">
          <span style="font-size:1.5rem;">▶️</span>
          <span style="font-weight:600;">YouTube (FoundationDocs)</span>
        </a>"""

# Replace the block of social links in contact.html
content = re.sub(
    r'<a href="#"[^>]*>.*?Instagram.*?</a>.*?<a href="#"[^>]*>.*?YouTube.*?</a>.*?<a href="#"[^>]*>.*?LinkedIn.*?</a>',
    new_socials,
    content,
    flags=re.DOTALL
)

with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added Facebook and Twitter to contact.html social block")
