const adminShell = document.getElementById('adminShell');
const sidebarToggleBtn = document.getElementById('sidebarToggleBtn');
const mobileDrawerBtn = document.getElementById('mobileDrawerBtn');
const sidebarBackdrop = document.getElementById('sidebarBackdrop');

if (adminShell) {
  // Restore collapsed sidebar preference on desktop
  if (window.innerWidth > 900 && localStorage.getItem('fedora_admin_sidebar') === 'collapsed') {
    adminShell.classList.add('is-collapsed');
  }

  if (sidebarToggleBtn) {
    sidebarToggleBtn.addEventListener('click', () => {
      const collapsed = adminShell.classList.toggle('is-collapsed');
      localStorage.setItem('fedora_admin_sidebar', collapsed ? 'collapsed' : 'expanded');
    });
  }

  if (mobileDrawerBtn) {
    mobileDrawerBtn.addEventListener('click', () => {
      adminShell.classList.toggle('mobile-open');
    });
  }

  if (sidebarBackdrop) {
    sidebarBackdrop.addEventListener('click', () => {
      adminShell.classList.remove('mobile-open');
    });
  }
}
