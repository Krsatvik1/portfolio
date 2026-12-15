<script>
  // The CV as a page. Same words as the PDF: both come from portfolio_2/docs/deliverables/cv/content.py,
  // whose build.py writes src/lib/cv.json and static/CV_Kumar_Satvik.pdf.
  import { borderAll } from "$lib/commonClasses.js";
  import cv from "$lib/cv.json";

  const ext = (u) => u && /^https?:/.test(u) && !u.startsWith("https://krsatvik.xyz");
  const href = (u) => (u && u.startsWith("https://krsatvik.xyz") ? u.replace("https://krsatvik.xyz", "") || "/" : u);
  const box = `${borderAll} bg-white bg-opacity-70`;
  const pad = "p-[5dvi] lg:p-[2dvi]";
</script>

<svelte:head>
  <title>KUMAR SATVIK | CV</title>
  <meta name="description" content="Kumar Satvik's CV: the projects done under Allotropes Design, his own products, and earlier work." />
  <meta property="og:title" content="KUMAR SATVIK | CV" />
  <meta property="og:description" content="Projects done under Allotropes Design, own products and earlier work." />
</svelte:head>

<div class="col-span-4"></div>
<!-- the site balances paragraphs; the CV's long lines read better filled -->
<svelte:element this="style">{`.cv-page p { text-wrap: pretty }`}</svelte:element>

<!-- head: name, line, contact, and the PDF -->
<div class="cv-page col-span-4 grid grid-cols-2 lg:grid-cols-4 mt-[15dvi] lg:mt-[5dvi]">
  <div class="{box} col-span-2 lg:col-span-3 {pad} py-[8dvi] lg:py-[2.5dvi] flex flex-col gap-[4dvi] lg:gap-[1.2dvi]">
    <h1 class="text-h1_sm lg:text-h1_lg font-['ringold-sans']">CV</h1>
    <p class="text-base_sm lg:text-base_lg lg:max-w-[40dvi]"><b class="font-semibold">{cv.name}.</b> {cv.pos}</p>
    <p class="text-base_sm lg:text-base_lg flex flex-wrap gap-x-[3dvi] lg:gap-x-[1dvi] gap-y-[1dvi] lg:gap-y-[0.3dvi]">
      {#each cv.contact as c}
        {#if c.url}<a class="underline underline-offset-2 decoration-stone-300 hover:decoration-stone-900" href={href(c.url)} target={ext(c.url) ? "_blank" : null} rel={ext(c.url) ? "noopener" : null}>{c.label}</a>{:else}<span>{c.label}</span>{/if}
      {/each}
    </p>
  </div>
  <a
    href="/CV_Kumar_Satvik.pdf"
    download="CV_Kumar_Satvik.pdf"
    class="{borderAll} col-span-2 lg:col-span-1 group flex items-end justify-between {pad} h-[20dvi] lg:h-auto bg-white hover:bg-stone-900 hover:text-white transition-colors duration-200"
  >
    <span class="font-['ringold-sans'] text-h2_sm lg:text-h2_lg">PDF</span>
    <span class="text-cap_sm lg:text-cap_lg font-bold">Download, 2 pages</span>
  </a>
</div>

{#each cv.sections as s}
  <div class="cv-page col-span-4 grid grid-cols-2 lg:grid-cols-4 mt-[15dvi] lg:mt-[5dvi]">
    <div class="{box} col-span-2 lg:col-span-1 {pad} min-h-[15dvi] lg:min-h-[5dvi] flex items-center">
      <h2 class="font-['ringold-sans'] text-h2_sm lg:text-h2_lg">{s.title}</h2>
    </div>
    {#if s.note}
      <div class="{box} col-span-2 lg:col-span-3 {pad} flex items-center">
        <p class="text-base_sm lg:text-base_lg">{s.note}</p>
      </div>
    {:else}
      <div class="hidden lg:block lg:col-span-3"></div>
    {/if}
    {#each s.items as w}
      <div class="{box} col-span-2 lg:col-span-1 {pad} flex flex-col gap-[1dvi] lg:gap-[0.3dvi]">
        <h3 class="text-cap_sm lg:text-cap_lg font-bold">{w.name}</h3>
        <p class="text-base_sm lg:text-base_lg flex flex-wrap gap-x-[3dvi] lg:gap-x-[0.8dvi]">
          {#each w.meta as m}
            {#if m.url}<a class="underline underline-offset-2 decoration-stone-300 hover:decoration-stone-900" href={href(m.url)} target={ext(m.url) ? "_blank" : null} rel={ext(m.url) ? "noopener" : null}>{m.label}</a>{:else}<span class="text-stone-500">{m.label}</span>{/if}
          {/each}
        </p>
      </div>
      <div class="{box} col-span-2 lg:col-span-3 {pad} flex flex-col gap-[2dvi] lg:gap-[0.6dvi] text-base_sm lg:text-base_lg">
        <p class="lg:max-w-[60dvi]">{w.what}</p>
        {#if w.impact}<p class="lg:max-w-[60dvi]"><b class="font-bold mr-[2dvi] lg:mr-[0.6dvi]">Impact</b>{w.impact}</p>{/if}
      </div>
    {/each}
  </div>
{/each}

<!-- capabilities -->
<div class="cv-page col-span-4 grid grid-cols-2 lg:grid-cols-4 mt-[15dvi] lg:mt-[5dvi]">
  <div class="{box} col-span-2 lg:col-span-4 {pad} min-h-[15dvi] lg:min-h-[5dvi] flex items-center">
    <h2 class="font-['ringold-sans'] text-h2_sm lg:text-h2_lg">Capabilities</h2>
  </div>
  {#each cv.caps as c}
    <div class="{box} col-span-2 lg:col-span-1 {pad} flex flex-col gap-[2dvi] lg:gap-[0.5dvi]">
      <h3 class="text-cap_sm lg:text-cap_lg font-bold">{c.k}</h3>
      <p class="text-base_sm lg:text-base_lg">{c.v}</p>
    </div>
  {/each}
</div>

<!-- experience -->
<div class="cv-page col-span-4 grid grid-cols-2 lg:grid-cols-4 mt-[15dvi] lg:mt-[5dvi]">
  <div class="{box} col-span-2 lg:col-span-4 {pad} min-h-[15dvi] lg:min-h-[5dvi] flex items-center">
    <h2 class="font-['ringold-sans'] text-h2_sm lg:text-h2_lg">Experience</h2>
  </div>
  {#each cv.before as b}
    <div class="{box} col-span-2 lg:col-span-1 {pad} flex flex-col gap-[1dvi] lg:gap-[0.3dvi]">
      <h3 class="text-cap_sm lg:text-cap_lg font-bold">{b.org}</h3>
      <p class="text-base_sm lg:text-base_lg text-stone-500">{b.y}</p>
      <p class="text-base_sm lg:text-base_lg">{b.role}</p>
    </div>
  {/each}
</div>

<div class="cv-page col-span-4 grid grid-cols-2 lg:grid-cols-4 mt-[15dvi] lg:mt-[5dvi] mb-[15dvi] lg:mb-[5dvi]">
  <div class="{box} col-span-2 lg:col-span-3 {pad} min-h-[15dvi] lg:min-h-[5dvi] flex items-center">
    <p class="text-base_sm lg:text-base_lg">{cv.foot}</p>
  </div>
  <a
    href="/CV_Kumar_Satvik.pdf"
    download="CV_Kumar_Satvik.pdf"
    class="{borderAll} col-span-2 lg:col-span-1 flex items-center justify-between {pad} min-h-[15dvi] lg:min-h-[5dvi] bg-white hover:bg-stone-900 hover:text-white transition-colors duration-200"
  >
    <span class="text-cap_sm lg:text-cap_lg font-bold">Download the PDF</span>
  </a>
</div>
