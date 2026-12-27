(() => {
    const MINUTE = 60 * 1000;
    const HOUR = 60 * MINUTE;
    const DAY = 24 * HOUR;

    const formatRelativeTime = (date) => {
        const diff = Date.now() - date.getTime();

        if (diff < MINUTE) {
            return "たった今";
        }
        if (diff < HOUR) {
            return `${Math.floor(diff / MINUTE)}分前`;
        }
        if (diff < DAY) {
            return `${Math.floor(diff / HOUR)}時間前`;
        }
        if (diff < 7 * DAY) {
            return `${Math.floor(diff / DAY)}日前`;
        }
        return null;
    };
    const updateTimes = ()=> {
        const times= document.querySelectorAll(".relative-time");
        times.forEach((time) => {
            if (!time.title) {
                time.title = time.textContent.trim();
            }
            const date = new Date(time.dateTime);
            const text = formatRelativeTime(date);
            if (text === null) {
                time.textContent = time.title;
            } else {
                time.textContent = text
            } 
        });
    };
    updateTimes();
    setInterval(updateTimes, MINUTE);
})();