// Mobile menu toggle
const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", String(isOpen));
  });

  navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navLinks.classList.remove("open");
      menuToggle.setAttribute("aria-expanded", "false");
    });
  });
}

// Active nav pill on scroll
const sections = document.querySelectorAll("section[id]");
const navItems = document.querySelectorAll(".nav-link");

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const id = entry.target.getAttribute("id");
        navItems.forEach((item) => {
          item.classList.toggle("active", item.getAttribute("href") === `#${id}`);
        });
      }
    });
  },
  { rootMargin: "-40% 0px -50% 0px", threshold: 0 }
);

sections.forEach((section) => observer.observe(section));

// Project details modal
const projectData = {
  churn: {
    category: "ANALYTICS & ML",
    title: "AI SaaS Customer Analytics Platform",
    metric: "7,032 records · ~80% model accuracy · Live on Streamlit",
    problem:
      "Identify why customers leave a telecom service and which customer segments carry the highest churn risk (IBM Telco Customer Churn dataset).",
    approach:
      "Cleaned the raw dataset with Pandas, performed exploratory data analysis (EDA), wrote SQL queries to evaluate churn across contract types and customer segments, trained a churn prediction model with scikit-learn, and deployed an interactive Streamlit web app alongside a Power BI dashboard.",
    results: [
      "Analyzed 7,032 customer records across service, billing, and tenure dimensions.",
      "Built a churn prediction model achieving ~80% accuracy.",
      "Delivered SQL insights, a Power BI dashboard, and a live deployed Streamlit application."
    ],
    live: "https://ai-saas-customer-analytics-4l8st2x9fjcq5hhacha8hr.streamlit.app",
    github: "https://github.com/aadityachaudhari15-ctrl/ai-saas-customer-analytics"
  },
  financial: {
    category: "ANALYTICS & BI",
    title: "Financial Report Analyst",
    metric: "Revenue +8.95% · Net Profit +14.25% · Live on Vercel",
    problem:
      "Convert an unstructured annual report PDF into structured, analysis-ready financial data to track year-over-year performance.",
    approach:
      "Extracted Standalone P&L figures from the Infosys Integrated Annual Report (FY2024–25 vs FY2025–26) using pdfplumber, cleaned line items with Pandas, computed YoY growth and key financial ratios (margins, effective tax rate), and built both a Power BI dashboard and a static web dashboard deployed on Vercel.",
    results: [
      "Revenue from operations grew +8.95% (₹1,36,592 Cr → ₹1,48,819 Cr).",
      "Net profit rose +14.25% (₹25,568 Cr → ₹29,211 Cr), outpacing revenue growth.",
      "Net profit margin improved from 18.72% to 19.63%; effective tax rate moved from 27.86% to 24.63%.",
      "Delivered both a live Vercel dashboard and a Power BI report (4 KPI cards, year slicer, 3 charts)."
    ],
    live: "https://infosys-financial-dashboard.vercel.app/",
    github: "https://github.com/aadityachaudhari15-ctrl/financial-report-analyst"
  }
};

const modal = document.getElementById("projectModal");
const modalClose = document.getElementById("modalClose");

document.querySelectorAll("[data-project]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const data = projectData[btn.dataset.project];
    if (!data || !modal) return;

    document.getElementById("modalCategory").textContent = data.category;
    document.getElementById("modalTitle").textContent = data.title;
    document.getElementById("modalMetric").textContent = data.metric;
    document.getElementById("modalProblem").textContent = data.problem;
    document.getElementById("modalApproach").textContent = data.approach;

    const resultsList = document.getElementById("modalResults");
    resultsList.innerHTML = "";
    data.results.forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      resultsList.appendChild(li);
    });

    document.getElementById("modalLive").href = data.live;
    document.getElementById("modalGithub").href = data.github;

    modal.hidden = false;
    document.body.style.overflow = "hidden";
  });
});

function closeModal() {
  if (!modal) return;
  modal.hidden = true;
  document.body.style.overflow = "";
}

if (modalClose) modalClose.addEventListener("click", closeModal);
if (modal) {
  modal.addEventListener("click", (e) => {
    if (e.target === modal) closeModal();
  });
}
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && modal && !modal.hidden) closeModal();
});
