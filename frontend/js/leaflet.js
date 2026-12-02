// 4. Initialize map: [latitude, longitude], zoom level
const map = L.map('map').setView([51.505, -0.09], 2);

// 5. Add OpenStreetMap tile layer
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);

// Optional: Add a marker with a popup