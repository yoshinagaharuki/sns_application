(() => {
    const searchForm = document.querySelector("#user-search-form");
    const searchInput = searchFrom.querySelector("input[name=q'']");

    //ユーザー表示用の関数
    const showUsers = (users) => {
        // 今表示されている一覧を空にする
        userList.innerHTML = "";

        if (users.length === 0) {
            const empty = document.createElement("p");
            empty.classList.add("empty-users");
            empty.textContent = "当てはまるユーザーがいません";
            userList.append(empty);
            return;
        }

        users.forEach((user) => {
            const link = document.createElement("a");
            link.classList.add("chat-user");
            link.href = user.url;
            link.textContent = user.username;
            userList.append(link);
        });
    };
    
    //ユーザー検索の関数
    const searchUsers = async () => {
        const param = new URLSearchParams({ q: searchInput.value });
        const url = `${searchForm.dataset.searchUrl}?${param}`;

        try {
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`検索に失敗しました（${response.status}）`);
            }
            const data = await response.json();
            showUsers(data.users);
        } catch (error) {
            console.error(error);
        }

        const response = await fetch(url);
        const data = await response.json();
        showUsers(data.users)
    };

    let timerId = null;

    searchInput.addEventListener("input", () => {
        clearTimeout(timerId);
        timerId = setTimeout(searchUsers, 300);
    });

    searchForm.addEventListener("submit", (event) => {
        event.preventDefault();
        clearTimeout(timerId);
        searchUsers();
    });
})();