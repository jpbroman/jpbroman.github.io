const photo = document.getElementById('profile-photo');

if (photo) {
  const applyPhotoFallback = () => {
    const fallback = photo.dataset.fallback;
    if (!fallback || photo.dataset.fallbackApplied) return;
    photo.dataset.fallbackApplied = 'true';
    photo.src = fallback;
    photo.alt = 'Profile picture placeholder for Peter Broman';
  };

  photo.addEventListener('error', applyPhotoFallback);

  // The error can fire before this script runs on a local file:// page.
  if (photo.complete && photo.naturalWidth === 0) {
    applyPhotoFallback();
  }
}

const revealItems = document.querySelectorAll('.reveal');

if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const revealObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' },
  );

  revealItems.forEach((item) => revealObserver.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add('visible'));
}

const navLinks = Array.from(document.querySelectorAll('.nav-links a'));
const sections = navLinks
  .map((link) => document.querySelector(link.getAttribute('href')))
  .filter(Boolean);

if ('IntersectionObserver' in window && sections.length) {
  const navObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        navLinks.forEach((link) => {
          link.classList.toggle('active', link.getAttribute('href') === `#${entry.target.id}`);
        });
      });
    },
    { rootMargin: '-35% 0px -55% 0px' },
  );

  sections.forEach((section) => navObserver.observe(section));
}

const year = document.getElementById('year');
if (year) {
  year.textContent = String(new Date().getFullYear());
}
