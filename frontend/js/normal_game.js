const map = document.querySelector("#map")

map.addEventListener("mousemove", function (event) {
    let x = event.clientX
    let y = event.clientY

    console.log(`x = ${x}  y = ${y}`)
})