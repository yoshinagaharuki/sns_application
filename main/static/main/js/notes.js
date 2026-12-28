document.addEventListener("DOMContentLoaded", () => {
    const csrfToken = document.body.dataset.csrfToken;
    const likeButtons = document.querySelectorAll(".like-btn");
  
    likeButtons.forEach((btn) => {
      btn.addEventListener("click", async () => {
        const url = btn.dataset.likeUrl;
        if (!url) return;
  
        try {
          const response = await fetch(url, {
            method: "POST",
            headers: {
              "X-CSRFToken": csrfToken,
              "X-Requested-With": "XMLHttpRequest",
            },
          });
  
          if (!response.ok) return;
  
          const data = await response.json();
          const countEl = btn.querySelector(".like-count");
          if (countEl) {
            countEl.textContent = data.like_count;
          }
          btn.classList.toggle("is-liked", Boolean(data.is_liked));
        } catch (err) {
          console.error("いいね通信エラー:", err);
        }
      });
    });
  });