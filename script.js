
  // Mobile menu
  function toggleMobileMenu() {
    const menu = document.getElementById('mobileMenu');
    menu.classList.toggle('open');
  }
  // Close mobile menu on link click
  document.querySelectorAll('.nav-mobile-menu a').forEach(a => {
    a.addEventListener('click', () => document.getElementById('mobileMenu').classList.remove('open'));
  });

  // Scroll animation
  const animatedEls = document.querySelectorAll('.fade-in, .slide-up, .slide-left, .slide-right, .zoom-in');
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e, i) => {
      if (e.isIntersecting) {
        setTimeout(() => e.target.classList.add('visible'), i * 80);
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.12 });
  animatedEls.forEach(el => io.observe(el));

  // Parallax
  window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    document.querySelectorAll('.img-parallax').forEach(el => {
      const speed = el.dataset.speed || 0.15;
      const rect = el.getBoundingClientRect();
      if(rect.top < window.innerHeight && rect.bottom > 0) {
        el.style.transform = `translateY(${(rect.top - window.innerHeight/2) * speed}px)`;
      }
    });
  });

  // Amount selector
  function selectAmt(btn) {
    document.querySelectorAll('.amt-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }

  // Donate handler
  function handleDonate() {
    const active = document.querySelector('.amt-btn.active');
    const amount = active ? active.textContent : '₹1,000';
    alert(`Thank you for choosing to donate ${amount}!\n\nIn a real integration, you'd be redirected to Razorpay or CCAvenue for secure payment. Your 80G receipt will be emailed within 24 hours.`);
  }

  // Count-up animation for impact numbers
  function animateCount(el, end, prefix = '', suffix = '') {
    let start = 0;
    const duration = 1800;
    const step = (ts) => {
      if (!start) start = ts;
      const progress = Math.min((ts - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = prefix + Math.floor(eased * end).toLocaleString('en-IN') + suffix;
      if (progress < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  const impactObs = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        animateCount(document.querySelectorAll('.impact-num')[0], 48000, '', 'K+');
        animateCount(document.querySelectorAll('.impact-num')[1], 12, '₹', 'Cr');
        animateCount(document.querySelectorAll('.impact-num')[2], 92, '', '%');
        animateCount(document.querySelectorAll('.impact-num')[3], 16, '', '+');
        impactObs.disconnect();
      }
    });
  }, { threshold: 0.5 });
  const impactEl = document.getElementById('impact'); if(impactEl) { impactObs.observe(impactEl); }



// Global Loader
window.addEventListener('load', () => {
  const loader = document.getElementById('global-loader');
  if (loader) {
    setTimeout(() => {
      loader.classList.add('hidden');
    }, 300);
  }
});
