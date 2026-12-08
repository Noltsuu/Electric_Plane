const map = L.map('map').setView([51.505, -0.09], 2);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    minZoom: 1,
    maxZoom: 3,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);


window.addEventListener("load", async function () {
    const lataus = document.querySelector("#lataus_nappi_on")
    const response_airport_name = await fetch(`http://127.0.0.1:3000/Stats/${localStorage.getItem("name")}`)
    const response_airport_name_json = await response_airport_name.json()
    const response_charging_station = await fetch(`http://127.0.0.1:3000/onko_lataus/${localStorage.getItem("name")}`)
    const response_charging_station_json = await response_charging_station.json()
    /* 
        console.log(response_airport_name_json)
        console.log(response_charging_station_json) */

    document.querySelector("#sijainti").innerHTML += `<p>Nykyinen</p>`
    document.querySelector("#sijainti").innerHTML += `<b>${response_airport_name_json[0].airport_name}</b>`
    if (response_charging_station_json == true) {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name} &#x2022; latausasema</p>`
    } else {
        document.querySelector("#sijainti").innerHTML += `<p>${response_airport_name_json[0].current_airport} &#x2022; ${response_airport_name_json[0].country_name}</p>`
        lataus.setAttribute("id", "lataus_nappi_off")
    }

    document.querySelector("#pisteytys").innerHTML += `<p>Pisteet</p>`
    document.querySelector("#pisteytys").innerHTML += `<p>${response_airport_name_json[0].score} / 100</p>`

    document.querySelector("#akku").innerHTML += `<p>Akku ${response_airport_name_json[0].battery}%</p>`

    /*     document.querySelector("#buffs").innerHTML += `<p>Buffit</p>`
        document.querySelector("#buffs").innerHTML += `<p id="buff_sahko">buff sähkö x1</p>`
     */
    const valinnat = await fetch(`http://127.0.0.1:3000/options/${localStorage.getItem("name")}/`)
    const valinnat_json = await valinnat.json()

    /* console.log(valinnat_json) */
    const Test = response_airport_name_json[0];
    L.circleMarker([Number(Test.latitude_deg), Number(Test.longitude_deg)], {
        radius: 10,
        color: 'blue',
        fillColor: 'blue',
        fillOpacity: 0.8
    }).addTo(map).bindPopup("Olet Tässää");
    for (let i = 0; i < valinnat_json.length; i++) {
        const div = document.createElement("div")
        div.setAttribute("class", "valinta")
        const t1 = document.createTextNode(`${i + 1}. ${valinnat_json[i].kohde.airport_name}`)
        const p1 = document.createElement("p")
        p1.appendChild(t1)
        div.appendChild(p1)
        L.circleMarker([Number(valinnat_json[i].kohde.latitude_deg), Number(valinnat_json[i].kohde.longitude_deg)], {
            radius: 8,
            color: 'red',
            fillColor: 'red',
            fillOpacity: 0.8
        }).addTo(map).bindPopup(`${valinnat_json[i].kohde.airport_name}`);

        if (response_airport_name_json[0].battery > valinnat_json[i].akku_kulu) {
            const t2 = document.createTextNode(`${valinnat_json[i].kohde.country_name} • ${valinnat_json[i].distance.toFixed(2)}km • +${valinnat_json[i].pisteet} p`)
            const p2 = document.createElement("p")
            p2.appendChild(t2)
            div.appendChild(p2)
            document.querySelector("#kohteet").appendChild(div)
        } else {
            const t2 = document.createTextNode(`${valinnat_json[i].kohde.country_name} • ${valinnat_json[i].distance.toFixed(2)}km • +${valinnat_json[i].pisteet} p • akku ei riitä`)
            const p2 = document.createElement("p")
            p2.appendChild(t2)
            div.appendChild(p2)
            document.querySelector("#kohteet").appendChild(div)
        }
        div.addEventListener("click", async function () {
            const lento = await fetch("http://127.0.0.1:3000/fly", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ name: `${localStorage.getItem("name")}`, ident: `${valinnat_json[i].kohde.ident}`, akku_kulu: valinnat_json[i].akku_kulu, pisteet: valinnat_json[i].pisteet, lat: valinnat_json[i].kohde.latitude_deg, lon: valinnat_json[i].kohde.longitude_deg })
            })
            const lento_json = await lento.json()
            /* console.log(lento_json) */
            if (lento_json.game_over == false && lento_json.won == true) {
                alert("voitit pelin")
                location.assign("http://localhost:10000/frontend/html/main.html")
            } else if (lento_json.game_over == true) {
                alert("hävisit pelin")
                location.assign("http://localhost:10000/frontend/html/main.html")
            } /* else {
                location.reload()
            } */
        })
    }

    lataus.addEventListener("click", async function () {
        const lataus_vastaus = await fetch(`http://127.0.0.1:3000/lataa/${localStorage.getItem("name")}/`)
        const lataus_vastaus_json = await lataus_vastaus.json()
        /* console.log(lataus_vastaus_json) */

        if (lataus_vastaus_json.laturi == true) {
            document.querySelector("#akku").innerHTML = ""
            document.querySelector("#akku").innerHTML += `<p>Akku 100%</p>`
            document.querySelector("#pisteytys").innerHTML = ""
            document.querySelector("#pisteytys").innerHTML += `<p>Pisteet</p>`
            document.querySelector("#pisteytys").innerHTML += `<p>${response_airport_name_json[0].score - 1} / 100</p>`
        }
    })
})