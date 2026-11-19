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
});
