const menuToggle = document.querySelector('.menu-toggle');
const navLinks = document.querySelector('.nav-links');
const links = document.querySelectorAll('.nav-links a');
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

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('show');
    }
  });
}, { threshold: 0.16 });

reveals.forEach((item) => revealObserver.observe(item));

const activeObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      links.forEach((link) => {
        link.classList.toggle('active', link.getAttribute('href') === `#${entry.target.id}`);
      });
    }
  });
}, { rootMargin: '-35% 0px -55% 0px' });

sections.forEach((section) => activeObserver.observe(section));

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
    if (projectUrl) {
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
  button.addEventListener('click', () => {
    openProjectModal(button);
  });
});

if (modalClose) {
  modalClose.addEventListener('click', closeModal);
}

if (modal) {
  modal.addEventListener('click', (event) => {
    if (event.target === modal) closeModal();
  });
}

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && modal && modal.classList.contains('show')) closeModal();
});

if (contactForm && formNote) {
  contactForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const submitButton = contactForm.querySelector('button[type="submit"]');
    const originalText = submitButton ? submitButton.textContent : 'KIRIM PESAN';

    if (submitButton) {
      submitButton.disabled = true;
      submitButton.textContent = 'Mengirim...';
    }

    try {
      const response = await fetch(contactForm.action || '/contact', {
        method: contactForm.method || 'POST',
        body: new FormData(contactForm),
      });

      const result = await response.json().catch(() => ({}));
      if (!response.ok) {
        throw new Error(result.message || 'Gagal mengirim pesan.');
      }

      formNote.textContent = result.message || 'Pesan berhasil dikirim. Terima kasih!';
      contactForm.reset();
    } catch (error) {
      formNote.textContent = error.message || 'Terjadi kesalahan saat mengirim pesan.';
    } finally {
      if (submitButton) {
        submitButton.disabled = false;
        submitButton.textContent = originalText;
      }
    }
  });
}
