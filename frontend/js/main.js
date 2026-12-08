const login_button = document.querySelector("#log_button_on")
const stop_button = document.querySelector("#stop")
/* const arcade = document.querySelector("#arcade") */
const normal = document.querySelector("#normal")
const logoff = document.querySelector("#log_button_off")

window.addEventListener("load", function () {
    if (localStorage.getItem("name") != "" && localStorage.getItem("name") != null && localStorage.getItem("name") != undefined) {
        login_button.setAttribute("id", "log_button_off")
        logoff.setAttribute("id", "log_button_on")
    }
})

logoff.addEventListener("click", function () {
    logoff.setAttribute("id", "log_button_off")
    login_button.setAttribute("id", "log_button_on")
    localStorage.removeItem("name")
})

login_button.addEventListener("click", async function () {
    login_button.setAttribute("id", "log_button_off")

    const prompt_name = prompt("Nimi")

    const response = await fetch(`http://127.0.0.1:3000/player_exists/${prompt_name}`)
    const response_json = await response.json()

    /* console.log(response_json) */

    if (response_json == true) {
        logoff.setAttribute("id", "log_button_on")
        localStorage.setItem("name", prompt_name)
    } else if (response_json == false) {
        const vastaus = confirm("Haluatko tehdä käyttäjän tällä nimellä?")
        if (vastaus == true) {
            const new_name = await fetch(`http://127.0.0.1:3000/Start/${prompt_name}`)
            const new_name_json = await new_name.json()
            logoff.setAttribute("id", "log_button_on")
            localStorage.setItem("name", prompt_name)
        } else if (vastaus == false) {
            login_button.setAttribute("id", "log_button_on")
        }
    } else {
        login_button.setAttribute("id", "log_button_on")
    }
})

stop_button.addEventListener("click", function () {
    window.close()
})

// arcade.addEventListener("click", function () {
    /* console.log(location.href) */
/*     const new_url = location.href.replace("main.html", "arcade.html")
    location.assign(new_url)
}) */

normal.addEventListener("click", function () {
    /* console.log(location.href) */
    const new_url = location.href.replace("main.html", "normal_game.html")
    location.assign("http://localhost:10000/frontend/html/normal_game.html")
})

fetch('http://127.0.0.1:3000/Leaderboard/')
    .then(res => res.json())
    .then(data => {
        document.getElementById('leaderboard-lista').innerHTML = data
            .slice(0, 5)
            .map((p, i) => `<div class="leaderboard-lista">
        <span>${i + 1}. ${p.player_name}</span>
        <span>${p.score}</span>
      </div>`)
            .join('');
    })