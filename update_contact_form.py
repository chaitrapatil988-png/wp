import re

with open('contact.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure validation.js is included
if 'validation.js' not in content:
    content = content.replace('</body>', '<script src="validation.js"></script>\n</body>')

new_contact_section = """<!-- ─── CONTACT ─── -->
<section id="contact" style="padding:7rem 8%;background:var(--cream);">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:5rem;align-items:start;" class="contact-layout">
    <div class="slide-right">
      <div class="section-label">Contact Information</div>
      <h2 class="section-title" style="color:var(--soil);">We'd love to hear from you.</h2>
      <p style="color:var(--subtext);font-size:1rem;line-height:1.8;margin-top:1rem;">Whether you want to donate, volunteer, partner with us for CSR, or simply learn more — reach out and a real person will respond within 24 hours.</p>
      <div style="margin-top:2.5rem;display:flex;flex-direction:column;gap:1.5rem;">
        <div class="fade-in" style="display:flex;gap:1rem;align-items:flex-start;">
          <div style="width:44px;height:44px;background:var(--mist);border:1px solid #E0D4C0;display:flex;align-items:center;justify-content:center;font-size:1.2rem;flex-shrink:0;border-radius:2px;">📞</div>
          <div>
            <div style="font-weight:600;font-size:0.9rem;color:var(--soil);">Phone Number</div>
            <div style="font-size:0.85rem;color:var(--subtext);margin-top:0.2rem;">+91 821 245 6789</div>
          </div>
        </div>
        <div class="fade-in" style="display:flex;gap:1rem;align-items:flex-start; transition-delay:0.1s">
          <div style="width:44px;height:44px;background:var(--mist);border:1px solid #E0D4C0;display:flex;align-items:center;justify-content:center;font-size:1.2rem;flex-shrink:0;border-radius:2px;">✉️</div>
          <div>
            <div style="font-weight:600;font-size:0.9rem;color:var(--soil);">Email Address</div>
            <div style="font-size:0.85rem;color:var(--subtext);margin-top:0.2rem;">info@stackly.com</div>
          </div>
        </div>
        <div class="fade-in" style="display:flex;gap:1rem;align-items:flex-start; transition-delay:0.2s">
          <div style="width:44px;height:44px;background:var(--mist);border:1px solid #E0D4C0;display:flex;align-items:center;justify-content:center;font-size:1.2rem;flex-shrink:0;border-radius:2px;">📍</div>
          <div>
            <div style="font-weight:600;font-size:0.9rem;color:var(--soil);">Address</div>
            <div style="font-size:0.85rem;color:var(--subtext);margin-top:0.2rem;">Stackly Technologies,<br>Bengaluru, Karnataka</div>
          </div>
        </div>
      </div>
    </div>
    <div class="slide-left" style="background:var(--white);border:none;border-radius:8px;padding:3.5rem;box-shadow:0 20px 50px rgba(0,0,0,0.06);">
      <h3 style="font-family:var(--font-display);font-size:2.2rem;font-weight:700;color:var(--soil);margin-bottom:0.5rem;letter-spacing:-0.5px;">Contact Form</h3>
      <p style="color:var(--subtext); font-size:0.95rem; margin-bottom:2.5rem; line-height:1.5;">Fill out the form below and our team will get back to you shortly.</p>
      
      <form class="form-container" onsubmit="handleValidatedSubmit(event, '404.html')">
        <div style="display:flex; flex-direction:column; gap:1.5rem;">
          <div class="form-group" style="position:relative;">
            <label style="display:block;font-size:0.75rem;color:var(--subtext);margin-bottom:0.5rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:600;">Name *</label>
            <input type="text" data-val="name" placeholder="Full name" style="width:100%;padding:1rem;background:#F9F9F9;border:1px solid rgba(0,0,0,0.05);color:var(--soil);font-size:0.95rem;border-radius:4px;outline:none;font-family:var(--font-body);transition:all 0.3s;"/>
          </div>
          <div class="form-group" style="position:relative;">
            <label style="display:block;font-size:0.75rem;color:var(--subtext);margin-bottom:0.5rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:600;">Email *</label>
            <input type="text" data-val="email" placeholder="you@email.com" style="width:100%;padding:1rem;background:#F9F9F9;border:1px solid rgba(0,0,0,0.05);color:var(--soil);font-size:0.95rem;border-radius:4px;outline:none;font-family:var(--font-body);transition:all 0.3s;"/>
          </div>
          <div class="form-group" style="position:relative;">
            <label style="display:block;font-size:0.75rem;color:var(--subtext);margin-bottom:0.5rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:600;">Subject *</label>
            <input type="text" data-val="name" placeholder="Subject" style="width:100%;padding:1rem;background:#F9F9F9;border:1px solid rgba(0,0,0,0.05);color:var(--soil);font-size:0.95rem;border-radius:4px;outline:none;font-family:var(--font-body);transition:all 0.3s;"/>
          </div>
          <div class="form-group" style="position:relative;">
            <label style="display:block;font-size:0.75rem;color:var(--subtext);margin-bottom:0.5rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:600;">Message *</label>
            <textarea data-val="name" rows="4" placeholder="Tell us how we can help…" style="width:100%;padding:1rem;background:#F9F9F9;border:1px solid rgba(0,0,0,0.05);color:var(--soil);font-size:0.95rem;border-radius:4px;outline:none;font-family:var(--font-body);resize:vertical;transition:all 0.3s;"></textarea>
          </div>
          <button type="submit" style="width:100%;padding:1rem;background:var(--saffron);color:var(--white);border:none;font-size:1.1rem;font-weight:700;cursor:pointer;border-radius:4px;letter-spacing:0.02em;font-family:var(--font-body);transition:all 0.3s;box-shadow:0 4px 15px rgba(226,114,66,0.3);">Submit Button</button>
        </div>
      </form>
    </div>
  </div>
</section>"""

content = re.sub(
    r'<!-- ─── CONTACT ─── -->.*?</section>',
    new_contact_section,
    content,
    flags=re.DOTALL
)

with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated contact.html")
