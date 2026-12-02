/* const canva = document.querySelector("canvas")
const context = canva.getContext('2d')
const map = document.querySelector("#map")

window.addEventListener("load", function () {
    context.drawImage(map, 0, 0, 300, 150)
})

canva.addEventListener("mousemove", function (event) {
    let x = event.clientX
    let y = event.clientY

    console.log(`x = ${x}  y = ${y}`)
}) */


const map = L.map('map').setView([51.505, -0.09], 2);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);
