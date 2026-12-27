(() => {
  const header = document.querySelector(".header");
  if (!header) return;

  const themeToggle = header.querySelector(".theme-toggle");
  try {
    const savedTheme = localStorage.getItem("theme");
    if (savedTheme === "light" || savedTheme === "dark") {
      document.body.classList.toggle("dark-theme", savedTheme === "dark");
    }
  } catch {
    // Theme changes still work for this page when storage is disabled.
  }
  themeToggle.setAttribute("aria-pressed", document.body.classList.contains("dark-theme"));
  themeToggle.hidden = false;
  themeToggle.addEventListener("click", () => {
    const dark = document.body.classList.toggle("dark-theme");
    themeToggle.setAttribute("aria-pressed", dark);
    try {
      localStorage.setItem("theme", dark ? "dark" : "light");
    } catch {
      // The current page already reflects the new theme.
    }
  });

  const menuToggle = header.querySelector(".menu-trigger");
  if (menuToggle) {
    const navigation = document.getElementById(menuToggle.getAttribute("aria-controls"));
    const isOpen = () => menuToggle.getAttribute("aria-expanded") === "true";
    const setOpen = (open) => menuToggle.setAttribute("aria-expanded", open);
    const inMenu = (target) => menuToggle.contains(target) || navigation.contains(target);

    menuToggle.hidden = false;
    menuToggle.addEventListener("click", () => setOpen(!isOpen()));
    window.addEventListener("resize", () => {
      if (isOpen() && getComputedStyle(menuToggle).display === "none") setOpen(false);
    });
    const closeOutside = (event) => {
      if (isOpen() && !inMenu(event.target)) setOpen(false);
    };
    document.addEventListener("click", closeOutside);
    document.addEventListener("focusin", closeOutside);
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && isOpen() && inMenu(event.target)) {
        setOpen(false);
        menuToggle.focus();
      }
    });
  }

  header.querySelectorAll(".site-header-disclosure").forEach((disclosure) => {
    const summary = disclosure.querySelector("summary");
    const closeOutside = (event) => {
      if (disclosure.open && !disclosure.contains(event.target)) disclosure.open = false;
    };
    document.addEventListener("click", closeOutside);
    document.addEventListener("focusin", closeOutside);
    disclosure.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && disclosure.open) {
        disclosure.open = false;
        summary.focus();
      }
    });
  });
})();
