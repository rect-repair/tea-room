const viewer = document.querySelector('#viewer');
const preview = viewer.querySelector('img');

for (const button of document.querySelectorAll('.zoom')) {
  button.addEventListener('click', () => {
    const poster = button.querySelector('img');
    preview.src = poster.src;
    preview.alt = poster.alt;
    viewer.showModal();
  });
}

viewer.querySelector('button').addEventListener('click', () => viewer.close());
viewer.addEventListener('click', event => {
  if (event.target === viewer) viewer.close();
});
