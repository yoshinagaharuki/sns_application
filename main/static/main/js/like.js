(() => {
    const likeForms = document.querySelectorAll(".post-like");

    likeForms.forEach((form) => {
        form.addEventListener("submit", async (event) => {
            event.preventDefault();

            const button = form.querySelector(".like-button");
            const count = form.querySelector(".like-count");

            button.disabled = true; 

            try { 
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: {
                        "X-Requested-With": "XMLHttpRequest",
                    },
                });

                if (!response.ok) {
                    throw new Error(`いいねに失敗しました（${response.status}）`);
                }

                const data = await response.json();

                // サーバーから返ってきた結果を画面に反映する
                button.classList.toggle("is-liked", data.is_liked);
                if (data.is_liked) {
                    button.textContent = "👍";
                } else {
                    button.textContent = "👍";
                }
                count.textContent = data.like_count;
                button.classList.remove("is-popping");
                count.classList.remove("is-popping");
                void button.offsetWidth;
                void count.offsetWidth;
                button.classList.add("is-popping");
                count.classList.add("is-popping");
                setTimeout(() => {
                    button.classList.remove("is-popping");
                    count.classList.remove("is-popping");
                }, 500);
            // 通信に失敗したときの処理（catch）と、最後に必ず実行する処理（finally）を追加
            } catch (error) {
                console.error(error);
                alert("いいねに失敗しました。時間をおいてもう一度お試しください。");
            } finally { // 成功しても失敗しても最後に実行する
                button.disabled = false;
            }
            
        });
    });
})();