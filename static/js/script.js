document.querySelectorAll('.alert').forEach(el => {
  const ms = parseInt(el.dataset.duration || 3000, 10);
  setTimeout(() => new bootstrap.Alert(el).close(), ms);
});