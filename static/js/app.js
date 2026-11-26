/**
 * FindIt@Bennett – Main Interactive Application Script
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Toggle
  const mobileToggle = document.getElementById('mobileToggle');
  const navLinks = document.getElementById('navLinks');

  if (mobileToggle && navLinks) {
    mobileToggle.addEventListener('click', () => {
      const isVisible = navLinks.style.display === 'flex';
      navLinks.style.display = isVisible ? 'none' : 'flex';
      if (!isVisible) {
        navLinks.style.flexDirection = 'column';
        navLinks.style.position = 'absolute';
        navLinks.style.top = '74px';
        navLinks.style.left = '0';
        navLinks.style.width = '100%';
        navLinks.style.backgroundColor = '#ffffff';
        navLinks.style.padding = '1.5rem';
        navLinks.style.boxShadow = '0 10px 15px rgba(0,0,0,0.1)';
        navLinks.style.zIndex = '999';
      }
    });
  }

  // 2. Auto-Dismiss Flash Alerts after 5 seconds
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-10px)';
      setTimeout(() => alert.remove(), 400);
    }, 5000);
  });

  // 3. Quick Demo Login Autofill Helper
  const demoButtons = document.querySelectorAll('[data-demo-role]');
  demoButtons.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const role = btn.getAttribute('data-demo-role');
      const emailInput = document.getElementById('loginEmail');
      const passwordInput = document.getElementById('loginPassword');

      if (emailInput && passwordInput) {
        if (role === 'admin') {
          emailInput.value = 'admin@bennett.edu.in';
          passwordInput.value = 'admin123';
        } else if (role === 'student') {
          emailInput.value = 'aarav.mehta@bennett.edu.in';
          passwordInput.value = 'student123';
        } else if (role === 'faculty') {
          emailInput.value = 'priya.sharma@bennett.edu.in';
          passwordInput.value = 'student123';
        }
      }
    });
  });

  // 4. Modal Open/Close System (Claim, Contact, QR Modal)
  setupModal('btnOpenClaimModal', 'claimModal', 'btnCloseClaimModal');
  setupModal('btnOpenContactModal', 'contactModal', 'btnCloseContactModal');
  setupModal('btnOpenQrModal', 'qrModal', 'btnCloseQrModal');

  function setupModal(openBtnId, modalId, closeBtnId) {
    const openBtn = document.getElementById(openBtnId);
    const modal = document.getElementById(modalId);
    const closeBtn = document.getElementById(closeBtnId);

    if (openBtn && modal) {
      openBtn.addEventListener('click', () => {
        modal.style.display = 'flex';
      });
    }

    if (closeBtn && modal) {
      closeBtn.addEventListener('click', () => {
        modal.style.display = 'none';
      });
    }

    if (modal) {
      modal.addEventListener('click', (e) => {
        if (e.target === modal) {
          modal.style.display = 'none';
        }
      });
    }
  }

  // 5. Generate Campus QR Code
  const qrCanvas = document.getElementById('campusQrCanvas');
  if (qrCanvas) {
    drawBennettQrCode(qrCanvas, window.location.origin);
  }

  function drawBennettQrCode(canvas, url) {
    const ctx = canvas.getContext('2d');
    const size = canvas.width;
    ctx.clearRect(0, 0, size, size);

    // Draw white background
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, size, size);

    // Draw stylized QR pattern for campus demonstration
    ctx.fillStyle = '#0b1e42';
    
    // Corners
    drawFinderPattern(ctx, 16, 16, 48);
    drawFinderPattern(ctx, size - 64, 16, 48);
    drawFinderPattern(ctx, 16, size - 64, 48);

    // Grid dots
    const step = 8;
    for (let x = 70; x < size - 70; x += step) {
      for (let y = 16; y < size - 16; y += step) {
        if (Math.sin(x * y + 42) > 0.05) {
          ctx.fillRect(x, y, 6, 6);
        }
      }
    }
    for (let x = 16; x < 70; x += step) {
      for (let y = 70; y < size - 70; y += step) {
        if (Math.cos(x * y + 17) > -0.1) {
          ctx.fillRect(x, y, 6, 6);
        }
      }
    }
    for (let x = size - 70; x < size - 16; x += step) {
      for (let y = 70; y < size - 16; y += step) {
        if (Math.sin(x + y * 3) > -0.2) {
          ctx.fillRect(x, y, 6, 6);
        }
      }
    }

    // Center Bennett Shield Logo badge
    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.arc(size / 2, size / 2, 28, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#0284c7';
    ctx.beginPath();
    ctx.arc(size / 2, size / 2, 24, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 14px sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('BU', size / 2, size / 2);
  }

  function drawFinderPattern(ctx, x, y, size) {
    ctx.fillStyle = '#0b1e42';
    ctx.fillRect(x, y, size, size);
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(x + 7, y + 7, size - 14, size - 14);
    ctx.fillStyle = '#0b1e42';
    ctx.fillRect(x + 14, y + 14, size - 28, size - 28);
  }

  // 6. Web Development (2026FSWD100) Client-Side Form Validation & DOM Scripting
  setupFormValidation();
  setupLiveClientSearch();
  setupCharacterCounters();

  function setupFormValidation() {
    const emailInputs = document.querySelectorAll('input[type="email"]');
    emailInputs.forEach(input => {
      input.addEventListener('input', () => {
        const val = input.value.trim().toLowerCase();
        let hint = input.parentElement.querySelector('.val-hint');
        if (!hint) {
          hint = document.createElement('div');
          hint.className = 'val-hint';
          hint.style.fontSize = '0.78rem';
          hint.style.marginTop = '0.25rem';
          hint.style.transition = 'all 0.2s ease';
          input.parentElement.appendChild(hint);
        }

        if (val.length === 0) {
          hint.textContent = '';
          input.style.borderColor = '';
        } else if (val.endsWith('@bennett.edu.in')) {
          hint.textContent = '✓ Verified Bennett University email format';
          hint.style.color = '#15803d';
          input.style.borderColor = '#16a34a';
        } else if (val.includes('@') && !val.endsWith('@bennett.edu.in')) {
          hint.textContent = 'ℹ️ Note: Official Bennett University address ends with @bennett.edu.in';
          hint.style.color = '#0284c7';
          input.style.borderColor = '#38bdf8';
        } else {
          hint.textContent = 'Please enter a valid email structure (user@bennett.edu.in)';
          hint.style.color = '#dc2626';
          input.style.borderColor = '#ef4444';
        }
      });
    });

    // Indian 10-digit mobile phone validation
    const phoneInputs = document.querySelectorAll('input[type="tel"]');
    phoneInputs.forEach(input => {
      input.addEventListener('input', () => {
        const val = input.value.trim().replace(/\D/g, ''); // strip non-digits
        input.value = val.substring(0, 10); // cap at 10 digits
        let hint = input.parentElement.querySelector('.phone-hint');
        if (!hint) {
          hint = document.createElement('div');
          hint.className = 'phone-hint';
          hint.style.fontSize = '0.78rem';
          hint.style.marginTop = '0.25rem';
          input.parentElement.appendChild(hint);
        }

        if (input.value.length === 0) {
          hint.textContent = '';
          input.style.borderColor = '';
        } else if (/^[6-9]\d{9}$/.test(input.value)) {
          hint.textContent = '✓ Valid 10-digit campus mobile number';
          hint.style.color = '#15803d';
          input.style.borderColor = '#16a34a';
        } else {
          hint.textContent = `10 digits required (${input.value.length}/10)`;
          hint.style.color = '#b45309';
          input.style.borderColor = '#f59e0b';
        }
      });
    });
  }

  function setupCharacterCounters() {
    const textareas = document.querySelectorAll('textarea[name="description"], textarea[name="proof_description"]');
    textareas.forEach(textarea => {
      const counter = document.createElement('div');
      counter.style.fontSize = '0.78rem';
      counter.style.color = '#64748b';
      counter.style.textAlign = 'right';
      counter.style.marginTop = '0.2rem';
      counter.textContent = `0 characters`;
      textarea.parentElement.appendChild(counter);

      textarea.addEventListener('input', () => {
        const len = textarea.value.length;
        counter.textContent = `${len} characters entered`;
        if (len < 20) {
          counter.style.color = '#b45309';
          counter.textContent += ` (Recommended: at least 20 for clear identification)`;
        } else {
          counter.style.color = '#15803d';
        }
      });
    });
  }

  function setupLiveClientSearch() {
    const searchInput = document.querySelector('input[name="q"]');
    const productCards = document.querySelectorAll('.product-card');

    if (searchInput && productCards.length > 0 && window.location.pathname.includes('/items')) {
      searchInput.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase().trim();
        let visibleCount = 0;

        productCards.forEach(card => {
          const text = card.textContent.toLowerCase();
          if (!query || text.includes(query)) {
            card.style.display = 'flex';
            visibleCount++;
          } else {
            card.style.display = 'none';
          }
        });

        const registryCounter = document.querySelector('.container p strong');
        if (registryCounter) {
          registryCounter.textContent = visibleCount;
        }
      });
    }
  }
});
