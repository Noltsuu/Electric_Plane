const login_button = document.querySelector("#log_button_on")
const stop_button = document.querySelector("#stop")

login_button.addEventListener("click", async function () {
    const name = document.querySelector("#login_button_off")
    login_button.setAttribute("id", "log_button_off")
    
    const prompt_name = prompt("Nimi")

    const response = await fetch(`http://127.0.0.1:3000/player_exists/${prompt_name}`)
    console.log(await response.text())
})

stop_button.addEventListener("click", function () {
    window.close()
})