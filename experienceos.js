// ExperienceOS – Plug-and-Play Personalization Engine

const EXPERIENCE_MAP = {
  DEFAULT: {
    headline: "The Best Monitors for Every Need",
    sub: "Trusted by professionals worldwide",
    cta: "Explore Monitors",
    img: "../assets/images/hero_default.jpg"
  },
  BUY: {
    headline: "Buy the Perfect 4K Monitor Today",
    sub: "Limited stock · Free shipping",
    cta: "Buy Now",
    img: "../assets/images/hero_buy.jpg"
  },
  COMPARE: {
    headline: "Compare the Best Monitors of 2026",
    sub: "Specs, prices, reviews side by side",
    cta: "Compare Models",
    img: "../assets/images/hero_compare.jpg"
  },
  RESEARCH: {
    headline: "Find the Right Monitor for Your Work",
    sub: "Gaming, coding, design & more",
    cta: "Read Buying Guide",
    img: "../assets/images/hero_research.jpg"
  }
};

// ---- Intent Detection (Simple but Real)
function detectIntent() {
  const params = new URLSearchParams(window.location.search);
  if (params.get("intent")) return params.get("intent").toUpperCase();

  if (document.referrer.includes("google")) return "RESEARCH";
  if (document.referrer.includes("facebook")) return "COMPARE";

  return "DEFAULT";
}

// ---- Apply Experience
function applyExperience(intent) {
  const exp = EXPERIENCE_MAP[intent] || EXPERIENCE_MAP.DEFAULT;

  document.getElementById("hero-headline").innerText = exp.headline;
  document.getElementById("hero-sub").innerText = exp.sub;
  document.getElementById("hero-cta").innerText = exp.cta;
  document.getElementById("hero-img").src = exp.img;

  console.log("[ExperienceOS]", {
    intent,
    applied: exp,
    reason: "Matched intent to finite template"
  });
}

applyExperience(detectIntent());


