const menuToggle = document.querySelector('.menu-toggle');
const navLinks = document.querySelector('.nav-links');
const links = document.querySelectorAll('.nav-links a[href^="#"]');
const sections = document.querySelectorAll('main section[id]');
const reveals = document.querySelectorAll('.reveal');
const modal = document.getElementById('imageModal');
const modalImg = modal ? modal.querySelector('.modal-image') : null;
const modalTitle = modal ? modal.querySelector('.modal-title') : null;
const modalDescription = modal ? modal.querySelector('.modal-description') : null;
const modalActionLink = modal ? modal.querySelector('.modal-action-link') : null;
const modalClose = modal ? modal.querySelector('.modal-close') : null;
const projectButtons = document.querySelectorAll('.project-open-btn');
const contactForm = document.getElementById('contactForm');
const formNote = document.getElementById('formNote');
const topicChips = document.querySelectorAll('.topic-chip');
const subjectInput = document.getElementById('subjectInput');

let selectedTopic = 'UI/UX Design';

// ==========================================================================
// SCROLL-DRIVEN ZOOM THROUGH THE "O" PORTAL (FED[O]RA)
// ==========================================================================
const heroZoomSection = document.querySelector('[data-hero-zoom]');
if (heroZoomSection && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const heroSticky = heroZoomSection.querySelector('.hero-sticky');
  const zoomPill = heroZoomSection.querySelector('[data-zoom-pill]');
  const zoomLeft = heroZoomSection.querySelector('[data-zoom-left]');
  const zoomRight = heroZoomSection.querySelector('[data-zoom-right]');
  const zoomFades = heroZoomSection.querySelectorAll('[data-zoom-fade]');

  let ticking = false;

  const updateHeroZoom = () => {
    const rect = heroZoomSection.getBoundingClientRect();
    const scrollable = Math.max(1, heroZoomSection.offsetHeight - window.innerHeight);
    const progress = Math.min(1, Math.max(0, -rect.top / scrollable));

    // Exponential zoom into the center of the "O" portal — lands directly on Fedora Lucky!
    const pillScale = 1 + Math.pow(progress, 2.0) * 16;
    const sideShift = progress * 44;
    const textOpacity = Math.max(0, 1 - progress * 2.2);
    const fadeOpacity = Math.max(0, 1 - progress * 2.8);
    const stickyOpacity = progress > 0.86 ? Math.max(0, 1 - (progress - 0.86) / 0.14) : 1;

    if (zoomPill) {
      zoomPill.style.transform = `scale(${pillScale.toFixed(3)})`;
    }
    if (zoomLeft) {
      zoomLeft.style.transform = `translate3d(${-sideShift.toFixed(2)}vw, 0, 0)`;
      zoomLeft.style.opacity = textOpacity.toFixed(3);
    }
    if (zoomRight) {
      zoomRight.style.transform = `translate3d(${sideShift.toFixed(2)}vw, 0, 0)`;
      zoomRight.style.opacity = textOpacity.toFixed(3);
    }
    zoomFades.forEach((el) => {
      el.style.opacity = fadeOpacity.toFixed(3);
      el.style.transform = `translate3d(0, ${(progress * -24).toFixed(1)}px, 0)`;
    });
    if (heroSticky) {
      heroSticky.style.opacity = stickyOpacity.toFixed(3);
    }

    ticking = false;
  };

  window.addEventListener(
    'scroll',
    () => {
      if (!ticking) {
        window.requestAnimationFrame(updateHeroZoom);
        ticking = true;
      }
    },
    { passive: true }
  );

  window.addEventListener('resize', updateHeroZoom, { passive: true });
  updateHeroZoom();
}

if (menuToggle && navLinks) {
  menuToggle.addEventListener('click', () => {
    const isOpen = navLinks.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  });

  links.forEach((link) => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    });
  });

  document.addEventListener('click', (event) => {
    if (!navLinks.classList.contains('open')) return;
    if (!event.target.closest('.navbar-pill')) {
      navLinks.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    }
  });
}

// Topic selector chips (UI/UX Design / Data Science)
topicChips.forEach((chip) => {
  chip.addEventListener('click', () => {
    topicChips.forEach((c) => c.classList.remove('is-active'));
    chip.classList.add('is-active');
    selectedTopic = chip.dataset.topic || 'UI/UX Design';
    if (subjectInput && !subjectInput.value.trim()) {
      subjectInput.placeholder = `Hi! I'd love to discuss a ${selectedTopic} project...`;
    }
  });
});

// Reveal on scroll
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('show');
      }
    });
  },
  { threshold: 0.12 }
);

reveals.forEach((item) => revealObserver.observe(item));

// Active nav link on scroll
const activeObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        links.forEach((link) => {
          link.classList.toggle('active', link.getAttribute('href') === `#${entry.target.id}`);
        });
      }
    });
  },
  { rootMargin: '-35% 0px -55% 0px' }
);

sections.forEach((section) => activeObserver.observe(section));

// Project preview modal
function openProjectModal(triggerButton) {
  if (!modal || !modalImg || !modalTitle || !modalDescription) return;

  const image = triggerButton.dataset.image || '';
  const title = triggerButton.dataset.title || 'Project';
  const description = triggerButton.dataset.description || '';
  const projectUrl = triggerButton.dataset.url || '';

  modalImg.src = image;
  modalImg.alt = title;
  modalTitle.textContent = title;
  modalDescription.textContent = description;

  if (modalActionLink) {
    if (projectUrl && projectUrl !== '#') {
      modalActionLink.href = projectUrl;
      modalActionLink.style.display = 'inline-flex';
    } else {
      modalActionLink.href = '#';
      modalActionLink.style.display = 'none';
    }
  }

  modal.classList.add('show');
  modal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
}

function closeModal() {
  if (!modal) return;
  modal.classList.remove('show');
  modal.setAttribute('aria-hidden', 'true');
  if (modalImg) modalImg.src = '';
  if (modalTitle) modalTitle.textContent = '';
  if (modalDescription) modalDescription.textContent = '';
  if (modalActionLink) {
    modalActionLink.href = '#';
    modalActionLink.style.display = 'none';
  }
  document.body.style.overflow = '';
}

projectButtons.forEach((button) => {
  button.addEventListener('click', () => openProjectModal(button));
});

if (modalClose) modalClose.addEventListener('click', closeModal);
if (modal) {
  modal.addEventListener('click', (event) => {
    if (event.target === modal) closeModal();
  });
}

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && modal && modal.classList.contains('show')) closeModal();
});

// ==========================================================================
// ALL PROJECTS GALLERY MODAL
// ==========================================================================
const allProjectsModal = document.getElementById('allProjectsModal');
const allProjectsClose = document.getElementById('allProjectsClose');
const openAllProjectsTriggers = document.querySelectorAll('[data-open-all-projects]');

function openAllProjectsGallery() {
  if (!allProjectsModal) return;
  allProjectsModal.classList.add('show');
  allProjectsModal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
}

function closeAllProjectsGallery() {
  if (!allProjectsModal) return;
  allProjectsModal.classList.remove('show');
  allProjectsModal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
}

openAllProjectsTriggers.forEach((trigger) => {
  trigger.addEventListener('click', openAllProjectsGallery);
  trigger.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      openAllProjectsGallery();
    }
  });
});

if (allProjectsClose) allProjectsClose.addEventListener('click', closeAllProjectsGallery);
if (allProjectsModal) {
  allProjectsModal.addEventListener('click', (event) => {
    if (event.target === allProjectsModal) closeAllProjectsGallery();
  });
}

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && allProjectsModal && allProjectsModal.classList.contains('show')) {
    closeAllProjectsGallery();
  }
});

// ==========================================================================
// COMPACT SKILLDO WORKS STRIP SCROLL CONTROLS
// ==========================================================================
const worksStrip = document.getElementById('worksStrip');
const worksPrevBtn = document.getElementById('worksPrevBtn');
const worksNextBtn = document.getElementById('worksNextBtn');

if (worksStrip) {
  if (worksPrevBtn) {
    worksPrevBtn.addEventListener('click', () => {
      worksStrip.scrollBy({ left: -240, behavior: 'smooth' });
    });
  }
  if (worksNextBtn) {
    worksNextBtn.addEventListener('click', () => {
      worksStrip.scrollBy({ left: 240, behavior: 'smooth' });
    });
  }
}

// ==========================================================================
// EXPERIENCE STATUS FILTER (ALL / ACTIVE / PAST)
// ==========================================================================
const expFilterButtons = document.querySelectorAll('[data-exp-filter]');
const expRows = document.querySelectorAll('.exp-row[data-exp-status]');

expFilterButtons.forEach((btn) => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.expFilter || 'all';
    expFilterButtons.forEach((b) => b.classList.toggle('is-active', b === btn));
    expRows.forEach((row) => {
      const status = row.dataset.expStatus;
      const shouldShow = filter === 'all' || status === filter;
      row.classList.toggle('is-hidden', !shouldShow);
    });
  });
});

// ==========================================================================
// 3D CURVED PERSPECTIVE ROTATING EXPERIENCE GALLERY
// ==========================================================================
const expGalleryTriggers = document.querySelectorAll('[data-exp-gallery]');
const expModal = document.getElementById('expGalleryModal');
const expModalClose = document.getElementById('expModalClose');
const expModalTitle = document.getElementById('expModalTitle');
const expModalPlace = document.getElementById('expModalPlace');
const expModalPeriod = document.getElementById('expModalPeriod');
const curvedStage = document.getElementById('curvedStage');
const curvedTrack = document.getElementById('curvedTrack');
const expModalControls = document.getElementById('expModalControls');
const expPrevBtn = document.getElementById('expPrevBtn');
const expNextBtn = document.getElementById('expNextBtn');
const expCarouselDots = document.getElementById('expCarouselDots');

let expPhotos = [];
let expIndex = 0;
let expAutoTimer = null;

function renderCurvedCarousel() {
  if (!curvedTrack) return;
  const total = expPhotos.length;
  const slides = curvedTrack.querySelectorAll('.curved-slide');
  const dots = expCarouselDots ? expCarouselDots.querySelectorAll('.carousel-dot') : [];
  const isMobile = window.innerWidth <= 768;
  const spacing = isMobile ? 165 : 235;

  slides.forEach((slide, i) => {
    let offset = i - expIndex;
    if (total > 2) {
      if (offset > total / 2) offset -= total;
      if (offset < -total / 2) offset += total;
    }

    const abs = Math.abs(offset);
    const visible = abs <= 2;

    // Curved concave 3D gallery arc (like a wrap-around panoramic showcase!)
    const tx = offset * spacing;
    const tz = -abs * abs * (isMobile ? 45 : 70);
    const rotY = -offset * (isMobile ? 22 : 26);
    const scale = abs === 0 ? 1 : abs === 1 ? 0.88 : 0.76;

    slide.style.transform = `translate(-50%, -50%) translate3d(${tx}px, 0, ${tz}px) rotateY(${rotY}deg) scale(${scale})`;
    slide.style.zIndex = String(20 - abs);
    slide.style.opacity = visible ? (abs === 0 ? '1' : abs === 1 ? '0.86' : '0.52') : '0';
    slide.style.pointerEvents = visible ? 'auto' : 'none';
    slide.style.filter = abs === 0 ? 'brightness(1)' : 'brightness(0.75)';
    slide.classList.toggle('is-center', abs === 0);
  });

  dots.forEach((dot, i) => dot.classList.toggle('is-active', i === expIndex));
}

function stopExpAutoRotate() {
  if (expAutoTimer) {
    clearInterval(expAutoTimer);
    expAutoTimer = null;
  }
}

function startExpAutoRotate() {
  stopExpAutoRotate();
  if (expPhotos.length > 1) {
    expAutoTimer = setInterval(() => {
      expIndex = (expIndex + 1) % expPhotos.length;
      renderCurvedCarousel();
    }, 3400);
  }
}

function openExpGallery(trigger) {
  if (!expModal || !curvedTrack) return;
  let parsed = [];
  try {
    parsed = JSON.parse(trigger.dataset.photos || '[]');
  } catch {
    parsed = [];
  }
  if (!Array.isArray(parsed) || parsed.length === 0) return;

  expPhotos = parsed;
  expIndex = 0;

  if (expModalTitle) expModalTitle.textContent = trigger.dataset.title || '';
  if (expModalPlace) expModalPlace.textContent = trigger.dataset.place || '';
  if (expModalPeriod) expModalPeriod.textContent = trigger.dataset.period || '';

  curvedTrack.innerHTML = '';
  if (expCarouselDots) expCarouselDots.innerHTML = '';

  expPhotos.forEach((url, idx) => {
    const slide = document.createElement('div');
    slide.className = 'curved-slide';
    const img = document.createElement('img');
    img.src = url;
    img.alt = `${trigger.dataset.title || 'Experience'} photo ${idx + 1}`;
    slide.appendChild(img);
    slide.addEventListener('click', () => {
      if (idx !== expIndex) {
        expIndex = idx;
        renderCurvedCarousel();
        startExpAutoRotate();
      }
    });
    curvedTrack.appendChild(slide);

    if (expCarouselDots) {
      const dot = document.createElement('button');
      dot.type = 'button';
      dot.className = 'carousel-dot';
      dot.setAttribute('aria-label', `Photo ${idx + 1}`);
      dot.addEventListener('click', () => {
        expIndex = idx;
        renderCurvedCarousel();
        startExpAutoRotate();
      });
      expCarouselDots.appendChild(dot);
    }
  });

  if (expModalControls) {
    expModalControls.style.display = expPhotos.length > 1 ? 'flex' : 'none';
  }

  expModal.classList.add('show');
  expModal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';

  renderCurvedCarousel();
  startExpAutoRotate();
}

function closeExpGallery() {
  if (!expModal) return;
  stopExpAutoRotate();
  expModal.classList.remove('show');
  expModal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
}

expGalleryTriggers.forEach((trigger) => {
  trigger.addEventListener('click', () => openExpGallery(trigger));
  trigger.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      openExpGallery(trigger);
    }
  });
});

if (expModalClose) expModalClose.addEventListener('click', closeExpGallery);
if (expModal) {
  expModal.addEventListener('click', (event) => {
    if (event.target === expModal) closeExpGallery();
  });
}

if (expPrevBtn) {
  expPrevBtn.addEventListener('click', () => {
    if (expPhotos.length < 2) return;
    expIndex = (expIndex - 1 + expPhotos.length) % expPhotos.length;
    renderCurvedCarousel();
    startExpAutoRotate();
  });
}

if (expNextBtn) {
  expNextBtn.addEventListener('click', () => {
    if (expPhotos.length < 2) return;
    expIndex = (expIndex + 1) % expPhotos.length;
    renderCurvedCarousel();
    startExpAutoRotate();
  });
}

if (curvedStage) {
  curvedStage.addEventListener('mouseenter', stopExpAutoRotate);
  curvedStage.addEventListener('mouseleave', startExpAutoRotate);

  let touchStartX = 0;
  curvedStage.addEventListener('touchstart', (e) => {
    touchStartX = e.touches[0].clientX;
    stopExpAutoRotate();
  }, { passive: true });
  curvedStage.addEventListener('touchend', (e) => {
    if (expPhotos.length < 2) return;
    const dx = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(dx) > 40) {
      expIndex = dx < 0 ? (expIndex + 1) % expPhotos.length : (expIndex - 1 + expPhotos.length) % expPhotos.length;
      renderCurvedCarousel();
    }
    startExpAutoRotate();
  }, { passive: true });
}

document.addEventListener('keydown', (event) => {
  if (!expModal || !expModal.classList.contains('show')) return;
  if (event.key === 'Escape') closeExpGallery();
  if (event.key === 'ArrowRight' && expPhotos.length > 1) {
    expIndex = (expIndex + 1) % expPhotos.length;
    renderCurvedCarousel();
    startExpAutoRotate();
  }
  if (event.key === 'ArrowLeft' && expPhotos.length > 1) {
    expIndex = (expIndex - 1 + expPhotos.length) % expPhotos.length;
    renderCurvedCarousel();
    startExpAutoRotate();
  }
});

window.addEventListener('resize', () => {
  if (expModal && expModal.classList.contains('show')) renderCurvedCarousel();
}, { passive: true });

// Contact form submit (preserves POST /contact + tags selected topic cleanly)
if (contactForm && formNote) {
  contactForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const submitButton = contactForm.querySelector('button[type="submit"]');
    const labelSpan = submitButton ? submitButton.querySelector('.submit-label') : null;
    const originalText = labelSpan ? labelSpan.textContent : 'Send Message';

    if (submitButton) submitButton.disabled = true;
    if (labelSpan) labelSpan.textContent = 'Sending...';

    try {
      const formData = new FormData(contactForm);
      const rawSubject = (formData.get('subject') || '').toString().trim();
      if (selectedTopic && rawSubject && !rawSubject.startsWith('[')) {
        formData.set('subject', `[${selectedTopic}] ${rawSubject}`);
      }

      const response = await fetch(contactForm.action || '/contact', {
        method: contactForm.method || 'POST',
        body: formData,
      });

      const result = await response.json().catch(() => ({}));
      if (!response.ok) {
        throw new Error(result.message || 'Failed to send message.');
      }

      formNote.textContent = 'Message sent successfully. Thank you!';
      contactForm.reset();
    } catch (error) {
      formNote.textContent = error.message || 'Something went wrong while sending your message.';
    } finally {
      if (submitButton) submitButton.disabled = false;
      if (labelSpan) labelSpan.textContent = originalText;
    }
  });
}
