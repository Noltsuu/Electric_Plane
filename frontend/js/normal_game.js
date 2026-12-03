const map = L.map('map').setView([51.505, -0.09], 2);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);


window.addEventListener("load", async function () {
    const response = await fetch(`http://127.0.0.1:3000/Stats/${localStorage.getItem("name")}`)
    const response_json = await response.json()

    console.log(response_json)

    document.querySelector("#sijainti").innerHTML += `<b>${response_json[0].airport_name}</b>`
})