const login_button = document.querySelector("#log_button_on")
const stop_button = document.querySelector("#stop")
const arcade = document.querySelector("#arcade")
const normal = document.querySelector("#normal")

login_button.addEventListener("click", async function () {
    const name = document.querySelector("#log_button_off")
    login_button.setAttribute("id", "log_button_off")
    
    const prompt_name = prompt("Nimi")

    const response = await fetch(`http://127.0.0.1:3000/player_exists/${prompt_name}`)
    const response_text = await response.text()
    console.log(response_text)

    if (response_text == "True") {
        name.innerHTML = prompt_name
        name.setAttribute("id", "#log_button_on")
    }
})

stop_button.addEventListener("click", function () {
    window.close()
})

arcade.addEventListener("click", function () {
    console.log(location.href)
    const new_url = location.href.replace("main.html", "arcade.html")
    location.assign(new_url)
})

normal.addEventListener("click", function () {
    console.log(location.href)
    const new_url = location.href.replace("main.html", "normal_game.html")
    location.assign("http://localhost:10000/frontend/html/leaflet.html")
})