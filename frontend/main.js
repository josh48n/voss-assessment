const baseElement = document.getElementById('base');
const zarElement = document.getElementById('zar');

async function fetchRate() {
  const base = baseElement.value;
  zarElement.value = 'Loading...';
  try {
    const res = await fetch(`/api/convert?base=${encodeURIComponent(base)}&target=ZAR`);
    if (!res.ok) throw new Error(`Request failed: ${res.status}`);
    const data = await res.json();
    if (typeof data.rate === 'number') {
      zarElement.value = data.rate.toFixed(6);
    } else {
      zarElement.value = 'N/A';
    }
  } catch (e) {
    zarElement.value = 'Error fetching rate';
    console.error(e);
  }
}

baseElement.addEventListener('change', fetchRate);
fetchRate();
