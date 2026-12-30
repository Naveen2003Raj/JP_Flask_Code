document.addEventListener("DOMContentLoaded", function () {

    const carousel = document.getElementById("testimonialList");
    const tabsBar = document.getElementById("testimonialTabs");
    const wrapper = document.querySelector(".testimonial-carousel-wrapper");
    const prevBtn = document.getElementById("testimonialPrev");
    const nextBtn = document.getElementById("testimonialNext");

    const modal = document.getElementById("testimonialModal");
    const modalImage = document.getElementById("modalTestimonialImage");
    const modalName = document.getElementById("modalTestimonialName");
    const modalRole = document.getElementById("modalTestimonialRole");
    const modalDescription = document.getElementById("modalTestimonialDescription");

    if (!carousel) return;

    const AUTO_PLAY_TIME = 3000;
    const SHORT_LENGTH = 140;

    const TABS = [
        { key: "students",      en: "Students",      ta: "மாணவர்கள்" },
        { key: "film_industry", en: "Film Industry", ta: "திரைத் துறை" },
        { key: "literature",    en: "Literature",    ta: "இலக்கியம்" }
    ];

    const TEXT = {
        en: { details: "View details", empty: "No testimonials in this category yet." },
        ta: { details: "மேலும் பார்க்க", empty: "இந்த வகையில் இன்னும் கருத்துகள் இல்லை." }
    };

    let testimonials = [];          // everything from the API
    let shown = [];                 // only the selected category
    let activeCat = "students";
    let userPicked = false;
    let currentIndex = 0;
    let autoPlay = null;

    const lang = () => (localStorage.getItem("site-lang") === "ta" ? "ta" : "en");
    const getCards = () => carousel.querySelectorAll(".testimonial-card");

    function esc(s) {
        const d = document.createElement("div");
        d.textContent = s || "";
        return d.innerHTML;
    }

    function shorten(text) {
        text = text || "";
        return text.length > SHORT_LENGTH
            ? text.slice(0, SHORT_LENGTH).trim() + "…"
            : text;
    }

    /* ---------- LOAD ---------- */

    async function loadTestimonials() {
        try {
            const res = await fetch(`/api/testimonials?lang=${lang()}`);
            testimonials = res.ok ? await res.json() : [];
        } catch (e) {
            testimonials = [];
        }

        /* if the default tab is empty, open the first tab that has reviews */
        if (!userPicked && !testimonials.some(t => t.category === activeCat)) {
            const first = TABS.find(tab => testimonials.some(t => t.category === tab.key));
            if (first) activeCat = first.key;
        }

        render();
    }

    /* ---------- TABS ---------- */

    function renderTabs() {
        if (!tabsBar) return;
        tabsBar.innerHTML = "";
        TABS.forEach(tab => {
            const b = document.createElement("button");
            b.type = "button";
            b.dataset.cat = tab.key;
            b.textContent = tab[lang()] || tab.en;
            if (tab.key === activeCat) b.classList.add("active");
            tabsBar.appendChild(b);
        });
    }

    if (tabsBar) {
        tabsBar.addEventListener("click", e => {
            const b = e.target.closest("button[data-cat]");
            if (!b) return;
            userPicked = true;
            activeCat = b.dataset.cat;
            render();
        });
    }

    /* ---------- RENDER (no star rating) ---------- */

    function render() {
        renderTabs();

        const text = TEXT[lang()];
        const viewText =
            (typeof translations !== "undefined" &&
                translations[lang()]?.testimonials?.review1?.viewDetails) ||
            text.details;

        shown = testimonials.filter(t => t.category === activeCat);

        if (!shown.length) {
            carousel.innerHTML = `<p class="testimonial-empty">${esc(text.empty)}</p>`;
            currentIndex = 0;
            return;
        }

        carousel.innerHTML = shown.map((t, i) => `
            <article class="testimonial-card" data-testimonial="${i}" data-typewrite-group>
                <div class="testimonial-top">
                    <img src="${esc(t.imagePath)}" alt="${esc(t.username)}" class="testimonial-avatar">
                    <div class="testimonial-person">
                        <h3 class="author-name" data-typewrite>${esc(t.username)}</h3>
                        ${t.tagline ? `<span class="author-role" data-typewrite>${esc(t.tagline)}</span>` : ""}
                    </div>
                </div>
                <p class="quote-text" data-typewrite>${esc(shorten(t.review))}</p>
                <button type="button" class="testimonial-details-btn"
                        onclick="openTestimonialModal(${i})">${viewText}</button>
            </article>
        `).join("");

        currentIndex = 0;
        carousel.scrollTo({ left: 0, behavior: "auto" });

        if (typeof window.observeTypewriteGroups === "function") {
            window.observeTypewriteGroups(carousel);
        } else {
            carousel.querySelectorAll("[data-typewrite]")
                .forEach(el => el.classList.add("typewrite-done"));
        }
    }

    /* ---------- CAROUSEL ---------- */

    function getCardWidth() {
        const card = getCards()[0];
        if (!card) return 0;
        const style = window.getComputedStyle(carousel);
        const gap = parseFloat(style.columnGap) || parseFloat(style.gap) || 0;
        return card.offsetWidth + gap;
    }

    function moveCarousel(direction) {
        const cards = getCards();
        const cardWidth = getCardWidth();
        if (!cards.length || !cardWidth) return;

        currentIndex += direction;
        if (currentIndex >= cards.length) currentIndex = 0;
        if (currentIndex < 0) currentIndex = cards.length - 1;

        carousel.scrollTo({ left: currentIndex * cardWidth, behavior: "smooth" });
    }

    function stopAutoPlay() {
        if (autoPlay) {
            clearInterval(autoPlay);
            autoPlay = null;
        }
    }

    function startAutoPlay() {
        stopAutoPlay();
        autoPlay = setInterval(() => moveCarousel(1), AUTO_PLAY_TIME);
    }

    function restartAutoPlay() {
        stopAutoPlay();
        startAutoPlay();
    }

    if (nextBtn) nextBtn.addEventListener("click", () => { moveCarousel(1); restartAutoPlay(); });
    if (prevBtn) prevBtn.addEventListener("click", () => { moveCarousel(-1); restartAutoPlay(); });

    if (wrapper) {
        wrapper.addEventListener("mouseenter", stopAutoPlay);
        wrapper.addEventListener("mouseleave", startAutoPlay);
    }

    window.addEventListener("resize", () => {
        const cardWidth = getCardWidth();
        if (!cardWidth) return;
        carousel.scrollTo({ left: currentIndex * cardWidth, behavior: "auto" });
    });

    /* ---------- MODAL ---------- */

    window.openTestimonialModal = function (i) {
        const t = shown[i];
        if (!t || !modal) return;

        modalImage.src = t.imagePath;
        modalImage.alt = t.username;
        modalName.textContent = t.username;
        modalRole.textContent = t.tagline || "";
        modalDescription.textContent = t.review;

        modal.classList.add("active");
        modal.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
        stopAutoPlay();
    };

    window.closeTestimonialModal = function () {
        if (!modal) return;
        modal.classList.remove("active");
        modal.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
        startAutoPlay();
    };

    const overlay = modal?.querySelector(".testimonial-modal-overlay");
    if (overlay) overlay.addEventListener("click", window.closeTestimonialModal);

    document.addEventListener("keydown", e => {
        if (e.key === "Escape" && modal && modal.classList.contains("active")) {
            window.closeTestimonialModal();
        }
    });

    /* ---------- START ---------- */

    document.addEventListener("languageChanged", loadTestimonials);
    loadTestimonials();
    startAutoPlay();
});