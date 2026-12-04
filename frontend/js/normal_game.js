const map = L.map('map').setView([51.505, -0.09], 2);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);


window.addEventListener("load", async function () {
    const response_airport_name = await fetch(`http://127.0.0.1:3000/Stats/${localStorage.getItem("name")}`)
    const response_airport_name_json = await response_airport_name.json()
    const response_charging_station = await fetch(`http://127.0.0.1:3000/charge/${localStorage.getItem("name")}`)
    const response_charging_station_json = await response_charging_station.json()

    console.log(response_airport_name_json)
    console.log(response_charging_station_json)

    document.querySelector("#sijainti").innerHTML += `<p>Nykyinen kenttä&#8734;</p>`
    document.querySelector("#sijainti").innerHTML += `<b>${response_airport_name_json[0].airport_name}</b>`
    if (response_charging_station_json == true) {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name} &#x2022; latausasema</p>`
    } else {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name}</p>`
    }

    document.querySelector("#pisteytys").innerHTML += `<p>Pisteet</p>`
    document.querySelector("#pisteytys").innerHTML += `<p>${response_airport_name_json[0].score} / 10</p>`

    document.querySelector("#akku").innerHTML += `<p>Akku ${response_airport_name_json[0].battery}%</p>`

    document.querySelector("#buffs").innerHTML += `<p>Buffit</p>`
    document.querySelector("#buffs").innerHTML += `<p id="buff_sahko">buff sähkö x1</p>`
})