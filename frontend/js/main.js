const login_button = document.querySelector("#log_button_on")
const stop_button = document.querySelector("#stop")

login_button.addEventListener("click", function () {
    login_button.setAttribute("id", "log_button_off")
})

stop_button.addEventListener("click", function () {
    window.close()
})