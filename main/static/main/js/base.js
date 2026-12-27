(() => {
    const settingsButton = document.querySelector("#settings-button");
    const settingsMenu = document.querySelector("#settings-menu");
    settingsButton.addEventListener("click", () => {
        settingsMenu.hidden = !settingsMenu.hidden;
    });
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            settingsMenu.hidden = true;
        }
    });
    document.addEventListener("click", (event) => {
        const clickedMenu = settingsMenu.contains(event.target);
        const clickedButton = settingsButton.contains(event.target);
        if (!clickedMenu && !clickedButton) {
            settingsMenu.hidden = true;
        }
    });
    const themeToggle= document.querySelector("#theme-toggle")
    const applyTheme = (isDark) => {
        document.documentElement.classList.toggle("dark-mode", isDark);
        themeToggle.checked = isDark;
    };
    applyTheme(localStorage.getItem("theme") === "dark");
    themeToggle.addEventListener("change", () => {
        applyTheme(themeToggle.checked);
        if (themeToggle.checked) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
    });
})();