const corsAttr = new EnableCorsAttribute("http://127.0.0.1:3000", "*", "*");

config.EnableCors(corsAttr);

const login_button = document.querySelector("#log_button_on")
const stop_button = document.querySelector("#stop")

login_button.addEventListener("click", async function () {
    const name = document.querySelector("#login_button_off")
    login_button.setAttribute("id", "log_button_off")

    const prompt_name = prompt("Nimi")
    fetch(`http://127.0.0.1:3000/player_exists/${prompt_name}`)
        .then(function (response) {
            if (response === true) {
                name.innerHTML = prompt_name
            }
        })
    /* 
        const response = await fetch(`http://127.0.0.1:3000/player_exists/${prompt_name}`) */
})

stop_button.addEventListener("click", function () {
    window.close()
})