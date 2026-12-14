// Every piece of work for the home page's carousel: client work first, then my own, then the older pieces.
// name: the card's heading; line: a few plain words under it.
// cover: a 16:9 poster in static/work (each page whole, as recorded); clip: a muted 16:9 loop beside it (same name, .mp4),
// played while on screen; its first frame is the poster.
// href: its page here, the live site, or the post.
export const work = [
  { id: "beanwise", year: "2026", name: "BeanWise", line: "A coffee school ready to sell its own seats", tags: "Website / Booking / Office App", href: "/beanwise", clip: true },
  { id: "blown", year: "2026", name: "Blown", line: "Site that feels luxurious", tags: "Website / CMS / Analytics / Live", href: "/blown", clip: true, dark: true },
  { id: "inland-power", year: "2026", name: "Inland Power", line: "One site in two languages", tags: "Website / CMS / Hindi / Live", href: "/inland-power", clip: true },
  { id: "inland-gate-pass", year: "2026", name: "Inland Gate Pass", line: "One pass per crew", tags: "Web App / Gate Pass / QR / Live", href: "/inland-gate-pass", clip: true },
  { id: "inland-compliance", year: "2026", name: "Inland Compliance", line: "Legal duties set up once", tags: "Web App / Legal Duties / Approvals", href: "/inland-compliance", clip: true },
  { id: "digital-intake", year: "2024–26", name: "Digital Intake", line: "An assessment platform for a psychology clinic", tags: "Product / Webapp / AI / NDA", href: "/digital-intake-and-assessment-platform", fit: "contain" },
  { id: "allotropes", year: "2026", name: "Allotropes", line: "My studio's name, mark and site", tags: "Brand / WebGL / Website / Live", href: "https://allotropes.design", clip: true },
  { id: "keep-working", year: "2026", name: "Keep Working", line: "Claude sessions on the desktop", tags: "macOS App / Open Source", href: "/get-keep-working", clip: true, dark: true },
  { id: "play", year: "2026", name: "Play", line: "Interaction films and a draw toy", tags: "Motion / Instagram / X", href: "/play", clip: true },
  { id: "traffic", year: "2026", name: "Traffic", line: "A game jam entry", tags: "Game / Godot / Top 5.4% for Creativity", href: "https://krsatvik1.itch.io/traffic", dark: true },
  { id: "refvault", year: "2026", name: "RefVault", line: "A local design reference vault", tags: "macOS App / Local AI", href: "https://dev.to/krsatvik1/refvault-a-local-first-design-reference-vault-powered-by-gemma-4-26b-moe-49fo", clip: true, dark: true },
  { id: "vr", year: "2024", name: "VR Study", line: "Understanding VR", tags: "VR and UX / Unity", href: "https://www.behance.net/gallery/213525891/Understanding-VR", clip: true, dark: true },
  { id: "creative-coding", year: "2024", name: "Creative Coding", line: "A designer's guide", tags: "Publication / Creative Coding", href: "https://www.behance.net/gallery/193824279/Creative-Coding-Designers-Guider", clip: true },
  { id: "invst", year: "2023", name: "INVST", line: "A trade simulator", tags: "Mobile App / UI Animation", href: "/invst-trade-simulator", clip: true },
  { id: "britinfotech", year: "2023", name: "Britinfotech", line: "An IT services company's site", tags: "Web Development / Live", href: "https://britinfotech.com/", clip: true },
  { id: "massive-works", year: "2023", name: "Massive Works", line: "A portfolio site", tags: "UI Animation / Web / CMS", href: "https://massiveworks.krsatvik.xyz/", clip: true, dark: true },
  { id: "parth", year: "2023", name: "Parth", line: "A portfolio site", tags: "UI Animation / Web / CMS / Live", href: "https://parthsuratwala.com/", clip: true, dark: true },
  { id: "noto", year: "2023", name: "NOTO", line: "An ad concept", tags: "Market Research / Ad Design", href: "https://www.behance.net/gallery/170368281/Ad-Concept-for-NOTO", clip: true },
  { id: "zine", year: "2022", name: "Zine", line: "The Art Deco movement", tags: "Art History / Publication", href: "https://www.behance.net/gallery/207261611/Zine-Art-Deco-Movement", dark: true },
].map((w) => ({ cover: `/work/${w.id}.webp`, ...w }));
