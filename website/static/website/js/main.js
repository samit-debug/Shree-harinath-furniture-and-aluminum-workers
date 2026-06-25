// JavaScript note:
// HTML page ka structure hai, CSS design hai, aur JavaScript interaction deta hai.
// Is file me mobile menu, work filter, aur estimate calculator ka logic hai.

const menuButton = document.querySelector(".menu-toggle");
const siteNav = document.querySelector(".site-nav");

if (menuButton && siteNav) {
    menuButton.addEventListener("click", () => {
        const isOpen = siteNav.classList.toggle("is-open");
        menuButton.setAttribute("aria-expanded", String(isOpen));
    });

    siteNav.querySelectorAll("a").forEach((link) => {
        link.addEventListener("click", () => {
            siteNav.classList.remove("is-open");
            menuButton.setAttribute("aria-expanded", "false");
        });
    });
}

const filterButtons = document.querySelectorAll(".filter-btn");
const workCards = document.querySelectorAll(".work-card");

filterButtons.forEach((button) => {
    button.addEventListener("click", () => {
        const selectedCategory = button.dataset.filter;

        filterButtons.forEach((item) => item.classList.remove("active"));
        button.classList.add("active");

        workCards.forEach((card) => {
            const shouldShow =
                selectedCategory === "all" || card.dataset.category === selectedCategory;
            card.hidden = !shouldShow;
        });
    });
});

const estimateType = document.querySelector("#estimate-type");
const estimateSize = document.querySelector("#estimate-size");
const estimateFinish = document.querySelector("#estimate-finish");
const estimateOutput = document.querySelector("#estimate-output");

function formatRupees(value) {
    return new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 0,
    }).format(value);
}

function updateEstimate() {
    if (!estimateType || !estimateSize || !estimateFinish || !estimateOutput) {
        return;
    }

    const baseRate = Number(estimateType.value);
    const size = Math.max(Number(estimateSize.value), 1);
    const finishMultiplier = Number(estimateFinish.value);
    const low = baseRate * size * finishMultiplier;
    const high = low * 1.2;

    estimateOutput.textContent = `${formatRupees(low)} - ${formatRupees(high)}`;
}

[estimateType, estimateSize, estimateFinish].forEach((field) => {
    if (field) {
        field.addEventListener("input", updateEstimate);
        field.addEventListener("change", updateEstimate);
    }
});

updateEstimate();
