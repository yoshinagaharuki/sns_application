const counters = document.querySelectorAll(".char-counter");
counters.forEach((counter) => {
const targetId = counter.getAttribute("for");
const textarea = document.getElementById(targetId);
const max = Number(counter.getAttribute("data-maxlength"));
const update = () => {
const length = textarea.value.length;
counter.textContent = length + "/" + max;
counter.classList.toggle("is-near-limit", length >= max * 0.9);
counter.classList.toggle("is-over-limit", length > max);
};
update();
textarea.addEventListener("input", update);
});