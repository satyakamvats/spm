(function () {
  const root = document.documentElement;

  const savedTheme = localStorage.getItem('sit-events-theme');
  if (savedTheme) root.dataset.theme = savedTheme;
  const themeToggle = document.querySelector('[data-theme-toggle]');
  if (themeToggle) themeToggle.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    localStorage.setItem('sit-events-theme', next);
  });

  const menuToggle = document.querySelector('[data-menu-toggle]');
  const nav = document.querySelector('[data-main-nav]');
  if (menuToggle && nav) menuToggle.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    menuToggle.setAttribute('aria-expanded', String(open));
  });

  document.querySelectorAll('.toast').forEach((toast, index) => {
    const close = toast.querySelector('.toast-close');
    if (close) close.addEventListener('click', () => toast.remove());
    window.setTimeout(() => toast.remove(), 5200 + index * 300);
  });

  document.querySelectorAll('[data-validate]').forEach(form => {
    form.addEventListener('submit', event => {
      let valid = true;
      form.querySelectorAll('input[required], textarea[required]').forEach(input => {
        const error = input.parentElement.querySelector('.field-error');
        input.classList.remove('has-error');
        if (error) error.textContent = '';
        if (!input.value.trim() || (input.type === 'password' && input.value.length < 6)) {
          valid = false;
          input.classList.add('has-error');
          if (error) error.textContent = input.type === 'password' ? 'Use at least 6 characters.' : 'This field is required.';
        }
      });
      if (!valid) event.preventDefault();
    });
  });

  const cards = Array.from(document.querySelectorAll('[data-event-card]'));
  const grid = document.querySelector('[data-event-grid]');
  const search = document.querySelector('[data-event-search]');
  const category = document.querySelector('[data-category-filter]');
  const sort = document.querySelector('[data-sort-events]');
  const noResults = document.querySelector('[data-no-results]');

  function cardCategory(card) { return (card.querySelector('[data-category-label]')?.textContent || '').toLowerCase(); }
  function renderEvents() {
    if (!cards.length) return;
    const query = (search?.value || '').toLowerCase().trim();
    const chosen = category?.value || 'all';
    const sortBy = sort?.value || 'date';
    const visible = cards.filter(card => {
      const matchesText = !query || `${card.dataset.title} ${card.dataset.venue}`.includes(query);
      const matchesCategory = chosen === 'all' || cardCategory(card).includes(chosen);
      return matchesText && matchesCategory;
    });
    visible.sort((a, b) => {
      if (sortBy === 'title') return a.dataset.title.localeCompare(b.dataset.title);
      if (sortBy === 'seats') return (Number(b.dataset.seats) - Number(b.dataset.attendees)) - (Number(a.dataset.seats) - Number(a.dataset.attendees));
      return a.dataset.date.localeCompare(b.dataset.date);
    });
    visible.forEach(card => grid.appendChild(card));
    cards.forEach(card => card.hidden = !visible.includes(card));
    if (noResults) noResults.hidden = visible.length !== 0;
  }
  [search, category, sort].forEach(control => control?.addEventListener('input', renderEvents));
  document.querySelector('[data-clear-filters]')?.addEventListener('click', () => { if (search) search.value = ''; if (category) category.value = 'all'; renderEvents(); });
  renderEvents();

  document.querySelectorAll('[data-event-card]').forEach(card => {
    const filled = Number(card.dataset.attendees || 0), total = Number(card.dataset.seats || 0), remaining = Math.max(total - filled, 0);
    const label = card.querySelector('[data-seat-label]');
    if (label) { label.textContent = card.dataset.status === 'cancelled' ? 'Unavailable' : remaining === 0 ? 'Full' : remaining <= Math.max(2, total * .2) ? 'Filling fast' : `${remaining} left`; label.className = remaining === 0 ? 'seat-alert full' : remaining <= Math.max(2, total * .2) ? 'seat-alert soon' : 'seat-alert'; }
    const date = new Date(card.dataset.date.replace(' ', 'T'));
    if (!Number.isNaN(date.getTime())) { const day = card.querySelector('[data-date-day]'); const month = card.querySelector('[data-date-month]'); const labelDate = card.querySelector('[data-date-label]'); if (day) day.textContent = date.getDate(); if (month) month.textContent = date.toLocaleDateString(undefined, { month: 'short' }); if (labelDate) labelDate.textContent = date.toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }); }
  });

  const statEvents = document.querySelector('[data-stat="events"]');
  if (statEvents) { statEvents.textContent = cards.filter(card => card.dataset.status !== 'cancelled').length; document.querySelector('[data-stat="seats"]').textContent = cards.reduce((sum, card) => sum + Math.max(Number(card.dataset.seats) - Number(card.dataset.attendees), 0), 0); document.querySelector('[data-stat="venues"]').textContent = new Set(cards.map(card => card.dataset.venue)).size; }

  const modal = document.querySelector('[data-event-modal]');
  const closeModal = () => { if (modal) { modal.hidden = true; document.body.classList.remove('modal-open'); } };
  document.querySelectorAll('[data-details-toggle]').forEach(button => button.addEventListener('click', () => { const card = button.closest('[data-event-card]'); const details = card.querySelector('.event-detail-data'); if (!modal || !details) return; modal.querySelector('[data-modal-title]').textContent = card.querySelector('h3').textContent; modal.querySelector('[data-modal-body]').innerHTML = details.innerHTML; modal.hidden = false; document.body.classList.add('modal-open'); }));
  document.querySelector('[data-modal-close]')?.addEventListener('click', closeModal);
  modal?.addEventListener('click', event => { if (event.target === modal) closeModal(); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') closeModal(); });

  const tableSearch = document.querySelector('[data-table-search]');
  tableSearch?.addEventListener('input', () => { const query = tableSearch.value.toLowerCase(); document.querySelectorAll('[data-attendee-table] tbody tr').forEach(row => row.hidden = !row.textContent.toLowerCase().includes(query)); });
})();
