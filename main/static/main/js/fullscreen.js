const images = document.querySelectorAll(".post-image")
const fullscreen =document.getElementById("fullscreen")
const fullscreenImage = document.getElementById("fullscreen-image")
const closeButton = document.querySelector(".fullscreen-close")
images.forEach((image) => {image.addEventListener("click", () => {
fullscreenImage.src = image.src;
fullscreenImage.alt = image.alt;
fullscreen.hidden = false; });
});
const closeFullscreen = () => {
    fullscreen.hidden = true;
    fullscreenImage.src = "";
};
closeButton.addEventListener("click", closeFullscreen);
fullscreen.addEventListener("click", (event) => {if (event.target === fullscreen) {closeFullscreen(); } });
document.addEventListener("keydown", (event) => {if (event.key === "Escape") { closeFullscreen(); } });