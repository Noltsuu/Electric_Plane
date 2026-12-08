const map = L.map('map').setView([51.505, -0.09], 2);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);

let reitti = null
let lentaa = false

function piirraReitti(a, b) {
    poistaReitti()
    reitti = L.polyline([a, b], { color: 'orange', weight: 3, dashArray: '6 8' }).addTo(map)
}

function poistaReitti() {
    if (reitti) map.removeLayer(reitti)
    reitti = null
}

const KONE_SVG = `<svg viewBox="0 0 24 24"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>`

function lenna(a, b) {
    return new Promise(function (valmis) {
        // kulma asteina (0 = pohjoinen)
        const pa = map.latLngToLayerPoint(a)
        const pb = map.latLngToLayerPoint(b)
        const kulma = Math.atan2(pb.x - pa.x, pa.y - pb.y) * 180 / Math.PI

        const kone = L.marker(a, {
            icon: L.divIcon({
                className: "kone",
                html: `<span style="transform: rotate(${kulma}deg)">${KONE_SVG}</span>`,
                iconSize: [30, 30],
                iconAnchor: [15, 15]
            })
        }).addTo(map)
        const jalki = L.polyline([a, a], { color: "orange", weight: 4 }).addTo(map)

        const kesto = 1500 //aika
        const alku = performance.now()

        function liiku(nyt) {
            const t = Math.min((nyt - alku) / kesto, 1)
            const piste = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]
            kone.setLatLng(piste)
            jalki.setLatLngs([a, piste])

            if (t < 1) requestAnimationFrame(liiku)
            else valmis()
        }
        requestAnimationFrame(liiku)
    })
}

window.addEventListener("load", async function () {
    const lataus = document.querySelector("#lataus_nappi_on")
    const buff = document.querySelector("#buff_nappi")
    const response_airport_name = await fetch(`http://127.0.0.1:3000/Stats/${localStorage.getItem("name")}`)
    const response_airport_name_json = await response_airport_name.json()
    const response_charging_station = await fetch(`http://127.0.0.1:3000/onko_lataus/${localStorage.getItem("name")}`)
    const response_charging_station_json = await response_charging_station.json()

    document.querySelector("#sijainti").innerHTML += `<p>Nykyinen</p>`
    document.querySelector("#sijainti").innerHTML += `<b>${response_airport_name_json[0].airport_name}</b>`
    if (response_charging_station_json == true) {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name} &#x2022; latausasema</p>`
    } else {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name}</p>`
        lataus.setAttribute("id", "lataus_nappi_off")
        buff.style.display = "none"
    }

    document.querySelector("#pisteytys").innerHTML += `<p>Pisteet</p>`
    document.querySelector("#pisteytys").innerHTML += `<p>${response_airport_name_json[0].score} / 100</p>`

    document.querySelector("#akku").innerHTML += `<p>Akku ${response_airport_name_json[0].battery}%</p>`

    document.querySelector("#buffs").innerHTML += `<p>Buffit</p>`
    document.querySelector("#buffs").innerHTML += `<p id="buff_sahko">buff sähkö x${response_airport_name_json[0].Buff_sahko}</p>`

    const valinnat = await fetch(`http://127.0.0.1:3000/options/${localStorage.getItem("name")}/`)
    const valinnat_json = await valinnat.json()

    const Test = response_airport_name_json[0];
    const sijainti = [Number(Test.latitude_deg), Number(Test.longitude_deg)]
    L.circleMarker(sijainti, {
        radius: 10,
        color: 'blue',
        fillColor: 'blue',
        fillOpacity: 0.8
    }).addTo(map).bindPopup("Olet Tässää");
    map.setView(sijainti, 2);

    for (let i = 0; i < valinnat_json.length; i++) {
        const kohde = [Number(valinnat_json[i].kohde.latitude_deg), Number(valinnat_json[i].kohde.longitude_deg)]
        const div = document.createElement("div")
        div.setAttribute("class", "valinta")
        const t1 = document.createTextNode(`${i + 1}. ${valinnat_json[i].kohde.airport_name}`)
        const p1 = document.createElement("p")
        p1.appendChild(t1)
        div.appendChild(p1)
        L.circleMarker(kohde, {
            radius: 8,
            color: 'red',
            fillColor: 'red',
            fillOpacity: 0.8
        }).addTo(map).bindPopup(`${valinnat_json[i].kohde.airport_name}`);

        const t2 = document.createTextNode(`${valinnat_json[i].kohde.country_name} • ${valinnat_json[i].distance.toFixed(2)}km • +${valinnat_json[i].pisteet} p`)
        const p2 = document.createElement("p")
        p2.appendChild(t2)
        div.appendChild(p2)
        document.querySelector("#kohteet").appendChild(div)

        div.addEventListener("mouseenter", function () {
            if (!lentaa) piirraReitti(sijainti, kohde)
        })
        div.addEventListener("mouseleave", function () {
            if (!lentaa) poistaReitti()
        })

        div.addEventListener("click", async function () {
        if (lentaa) return
        lentaa = true
        poistaReitti()          
        await lenna(sijainti, kohde)
            const lento = await fetch("http://127.0.0.1:3000/fly", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ name: `${localStorage.getItem("name")}`, ident: `${valinnat_json[i].kohde.ident}`, akku_kulu: valinnat_json[i].akku_kulu, pisteet: valinnat_json[i].pisteet, lat: valinnat_json[i].kohde.latitude_deg, lon: valinnat_json[i].kohde.longitude_deg })
            })
            const lento_json = await lento.json()
            if (lento_json.game_over == false && lento_json.won == true) {
                alert("voitit pelin")
                location.assign("http://localhost:10000/frontend/html/main.html")
            } else if (lento_json.game_over == true) {
                alert("hävisit pelin")
                location.assign("http://localhost:10000/frontend/html/main.html")
            } else {
                location.reload()
            }
        })
    }

    lataus.addEventListener("click", async function () {
        const lataus_vastaus = await fetch(`http://127.0.0.1:3000/lataa/${localStorage.getItem("name")}/`)
        const lataus_vastaus_json = await lataus_vastaus.json()

        if (lataus_vastaus_json.laturi == true) {
            document.querySelector("#akku").innerHTML = ""
            document.querySelector("#akku").innerHTML += `<p>Akku 100%</p>`
            document.querySelector("#pisteytys").innerHTML = ""
            document.querySelector("#pisteytys").innerHTML += `<p>Pisteet</p>`
            document.querySelector("#pisteytys").innerHTML += `<p>${response_airport_name_json[0].score - 1} / 100</p>`
        }
    })

    buff.addEventListener("click", async function () {
        await fetch(`http://127.0.0.1:3000/add/buff/${localStorage.getItem("name")}/`)
        location.reload()
    })
})