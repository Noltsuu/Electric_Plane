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


import {LeafletMap, TileLayer} from 'leaflet';
import 'leaflet/styles.css';

const map = new LeafletMap('map').setView([51.505, -0.09], 13);

new TileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
	maxZoom: 19,
	attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);