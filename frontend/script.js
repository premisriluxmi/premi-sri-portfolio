
// Display current year in footer
document.getElementById("year").textContent =
    new Date().getFullYear();


// Mobile navigation
const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

menuToggle.addEventListener("click", () => {

    const isOpen = navLinks.classList.toggle("open");

    menuToggle.setAttribute("aria-expanded", String(isOpen));

    menuToggle.querySelector("span").textContent =
        isOpen ? "close" : "menu";

});


// Close mobile menu after clicking a link
document.querySelectorAll("#navLinks a").forEach((link) => {

    link.addEventListener("click", () => {

        navLinks.classList.remove("open");

        menuToggle.setAttribute("aria-expanded", "false");

        menuToggle.querySelector("span").textContent = "menu";

    });

});


// Active navigation section
const sections = document.querySelectorAll(
    "main section[id], footer[id]"
);

const navItems = document.querySelectorAll(".nav-links a");

const observer = new IntersectionObserver((entries) => {

    entries.forEach((entry) => {

        if (!entry.isIntersecting) return;

        navItems.forEach((item) => {

            item.classList.toggle(
                "active",
                item.getAttribute("href") === `#${entry.target.id}`
            );

        });

    });

}, {
    rootMargin: "-35% 0px -55% 0px"
});

sections.forEach((section) => observer.observe(section));


// Check FastAPI connection
async function checkBackend() {

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/api/health"
        );

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        const data = await response.json();

        console.log("Backend connected:", data.message);

    } catch (error) {

        console.log(
            "FastAPI is not running. Frontend still works."
        );

    }

}

checkBackend();
