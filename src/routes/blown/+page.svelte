<script>
  import { borderAll } from "$lib/commonClasses.js";
  import Journey from "$lib/components/Journey.svelte";
  import Title from "$lib/components/Title.svelte";
  import Body from "$lib/components/Body.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import brush from "$lib/components/icons/brush.svelte";
  import code from "$lib/components/icons/code.svelte";
  import research from "$lib/components/icons/research.svelte";
  import tie from "$lib/components/icons/tie.svelte";
  import route from "$lib/components/icons/route.svelte";
  import flow1 from "$lib/components/icons/flow1.svelte";
  import color from "$lib/components/icons/color.svelte";
  import font from "$lib/components/icons/font.svelte";
  import checkList from "$lib/components/icons/checkList.svelte";
  import learn from "$lib/components/icons/learn.svelte";
  import ExternalLink from "$lib/components/icons/external-link.svelte";
  import BlownStory from "./BlownStory.svelte";

  // Journey 1 from the research (docs/research in the Blown repo); its fifth stage was the interstitial, now gone
  const explorer = [
    {
      name: "The first screen",
      doing: "Lands on the first screen and is asked to find the nearest salon.",
      thinking: "Which Blown is most convenient for my visit today?",
      built: "Sharing a location takes them straight to the salons.",
    },
    {
      name: "The salons",
      doing: "Scrolls the salon cards and reads what each one is known for.",
      thinking: "Indiranagar is closest to me.",
      built: "The closest salon is highlighted, or the flagship if no location was shared.",
    },
    {
      name: "A salon",
      doing: "Opens a salon to see its artists and its menu.",
      thinking: "The menu is clear and premium.",
      built: "On a phone the salon opens full screen over the page.",
    },
    {
      name: "Book",
      doing: "Picks Book or WhatsApp.",
      thinking: "I'll chat to the specialist first, then secure my slot.",
      built: "Book and WhatsApp stay at the bottom of the open salon.",
    },
  ];

  // Blown's platinum is one colour stepped by opacity (globals.css in the Blown repo)
  const platinum = [80, 60, 40, 20, 12, 8];
  // the five home directions exported from the Blown repo (docs/export); A3 and A4 were dropped before export
  const directions = [
    { id: "a1", w: 1200, h: 3888, name: "Cinematic Dark" },
    { id: "a2", w: 720, h: 2155, name: "Swiss Editorial" },
    { id: "a5", w: 720, h: 2160, name: "Motion Architecture" },
    { id: "a6", w: 720, h: 2265, name: "Magazine Collector" },
    { id: "a7", w: 720, h: 3603, name: "The Monolith" },
  ];
  // The five directions take turns: one window scrolls down its whole home page and back up while the others hold
  // at their top, chosen first. Speed comes from each page's length, about a window height a second at the fastest
  // (the longest page, The Monolith, a little quicker so its turn stays under ten seconds each way).
  // Built with measured pixels (no CSS variables), so a page image that lands late can't leave a window frozen.
  function pageTour(grid) {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const wins = [...grid.querySelectorAll("[data-window]")];
    const imgs = wins.map((w) => w.querySelector("img"));
    const ease = "cubic-bezier(0.45, 0, 0.55, 1)";
    let anims = [];
    let on = false;
    let last = "";
    const build = () => {
      if (imgs.some((im) => !im.offsetHeight)) return; // the width/height attributes give each page its height before it loads
      const ends = wins.map((w, i) => Math.min(0, w.clientHeight - imgs[i].offsetHeight));
      const key = ends.join();
      if (key == last) return;
      last = key;
      const legs = wins.map((w, i) => Math.min(9, Math.max(2, -ends[i] / w.clientHeight / 0.65))); // seconds down, and back up
      const hold = 1.2;
      const rest = 0.8;
      const T = legs.reduce((a, d) => a + 2 * d + hold + rest, 0);
      const p = anims[0] ? (anims[0].currentTime % (anims[0].effect.getTiming().duration || 1)) / anims[0].effect.getTiming().duration : 0;
      anims.forEach((a) => a.cancel());
      let t = 0;
      anims = imgs.map((im, i) => {
        const d = legs[i];
        const y = (v) => ({ transform: `translateY(${v}px)` });
        const k = [
          { ...y(0), offset: 0 },
          { ...y(0), offset: t / T, easing: ease },
          { ...y(ends[i]), offset: (t + d) / T },
          { ...y(ends[i]), offset: (t + d + hold) / T, easing: ease },
          { ...y(0), offset: (t + 2 * d + hold) / T },
          { ...y(0), offset: 1 },
        ];
        t += 2 * d + hold + rest;
        const a = im.animate(k, { duration: T * 1000, iterations: Infinity });
        a.currentTime = p * T * 1000;
        if (!on) a.pause();
        return a;
      });
    };
    const ro = new ResizeObserver(build);
    wins.forEach((w) => ro.observe(w));
    imgs.forEach((im) => ro.observe(im));
    const io = new IntersectionObserver(
      (es) => {
        on = es[es.length - 1].isIntersecting; // the latest entry, when a leave and a return arrive together
        anims.forEach((a) => (on ? a.play() : a.pause()));
      },
      { threshold: 0.15 }
    );
    io.observe(grid);
    build();
    return { destroy: () => (ro.disconnect(), io.disconnect(), anims.forEach((a) => a.cancel())) };
  }
  const stack = ["Next.js", "TypeScript", "Tailwind CSS", "Framer Motion", "GSAP", "Payload CMS", "Postgres", "GA4"];
</script>

<svelte:head>
  <title>KUMAR SATVIK | Blown</title>
  <meta
    name="description"
    content="Blown: a site that feels luxurious for four premium salons in Bengaluru, and a CMS the team runs from a phone. Researched, designed and built by Kumar Satvik."
  />
  <meta property="og:title" content="Blown, by Kumar Satvik" />
  <meta
    property="og:description"
    content="A site that feels luxurious for four premium salons in Bengaluru, and a CMS the team runs from a phone."
  />
</svelte:head>

<div class="col-span-4"></div>

<!-- header -->
<div class="lg:col-span-4 col-span-4 grid grid-cols-2 lg:grid-cols-4 bg-white bg-opacity-70">
  <div class="{borderAll} lg:col-span-4 col-span-2 grid grid-cols-2 lg:grid-cols-4 lg:h-[35dvi]">
    <div
      class="flex-col p-[5dvi] py-[10dvi] lg:p-[2dvi] justify-center gap-[4dvi] lg:gap-[1.5dvi] flex col-span-2 lg:col-span-3"
    >
      <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">Website / CMS / Analytics / Live</div>
      <div class="text-h1_sm lg:text-h1_lg font-['ringold-sans']">Blown: Site That Feels Luxurious</div>
      <p class="text-base_sm lg:text-base_lg lg:max-w-[32dvi]">
        Blown runs four premium salons in Bengaluru. A women's haircut there costs up to ₹2,599, and most visitors come to the site on a phone. I built a site that makes that price feel worth booking, and a CMS the team runs from their phones.
      </p>
    </div>
    <div class="h-full flex flex-col justify-end col-span-2 lg:col-span-1 -ml-[1px] lg:ml-0">
      <Title label="Role" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" marginT={true} />
      <Body label="Research, design and build" sm_col_span="2" lg_col_span="1" text_col="col-span-1" height="h-[15dvi] lg:h-[5dvi]" />
      <a
        href="https://blown.co.in"
        target="_blank"
        rel="noopener"
        class="{borderAll} group flex items-center justify-between h-[15dvi] lg:h-[5dvi] p-[5dvi] lg:p-[2dvi] bg-white hover:bg-stone-900 hover:text-white transition-all duration-200"
      >
        <span class="text-cap_sm lg:text-cap_lg font-bold uppercase">blown.co.in</span>
        <span class="w-[6dvi] h-[6dvi] lg:w-[1.4dvi] lg:h-[1.4dvi] stroke-[0.1rem]"><ExternalLink /></span>
      </a>
    </div>
  </div>
</div>

<!-- the story: 01 Luxury, 02 Control, 03 Impact -->
<!-- laptops: the story scrubbed by scroll. Phones: the page scrolls normally and the phone plays on its own -->
<div class="hidden lg:contents"><BlownStory media="(min-width: 1024px)" /></div>
<div class="contents lg:hidden">
  <BlownStory mode="play" media="(max-width: 1023px)" from={0} to={0.35} only={0} />
  <BlownStory mode="play" media="(max-width: 1023px)" from={0.39} to={0.8} only={1} />
  <BlownStory mode="play" media="(max-width: 1023px)" from={1} to={1} only={2} />
</div>

<!-- roles -->
<div class="lg:mt-[5dvi] flex lg:hidden mt-[15dvi] w-fit col-span-4">
  <IconBox><svelte:component this={research} /></IconBox>
  <IconBox><svelte:component this={brush} /></IconBox>
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Title
  label="Roles"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[15dvi] lg:h-[5dvi]"
  overide="lg:mt-[5dvi]"
/>
<div class="lg:mt-[5dvi] lg:flex hidden">
  <IconBox><svelte:component this={research} /></IconBox>
  <IconBox><svelte:component this={brush} /></IconBox>
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Body
  overide="lg:col-start-1"
  label="Read Blown's brief and old content, then wrote down how three kinds of visitor use the site: someone new, a regular, and someone who only shops."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Researcher"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Designed five looks for the home page in Blown's platinum and black, chose Cinematic Dark, and fitted it to the phone, where most visitors are."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Designer"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Built the site and the CMS, set up the analytics, put it live, and wrote the team a guide to running it."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Developer"
  height="h-auto lg:min-h-[10dvi]"
/>

<!-- client's problem -->
<div class="flex justify-end lg:col-start-1 mt-[15dvi] lg:mt-[5dvi] w-fit lg:w-auto">
  <IconBox><svelte:component this={tie} /></IconBox>
</div>
<div
  class="col-span-4 lg:col-span-1 h-[20dvi] lg:h-[10dvi] {borderAll} lg:mt-[5dvi] font-['ringold-sans'] text-h2_sm lg:text-h2_lg p-[5dvi] bg-white bg-opacity-70 lg:p-[2dvi] flex items-center"
>
  <p>Client’s Problem</p>
</div>
<div
  class="col-span-4 lg:col-span-2 h-auto lg:h-[10dvi] {borderAll} lg:mt-[5dvi] text-base_sm lg:text-base_lg p-[5dvi] lg:p-[2dvi] flex items-center bg-white bg-opacity-70"
>
  <p>
    Booking happens on Fresha and products sell on Shopify, so the site has to send people to both. The menu runs past twenty categories, the offers change every month, and no one on the team builds websites.
  </p>
</div>

<!-- roadmap -->
<div class="lg:hidden mt-[30dvi] col-span-4">
  <IconBox><svelte:component this={route} /></IconBox>
  <!-- phones: the heading before its sentence -->
  <Title label="Roadmap" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-[15dvi]" />
</div>
<Body
  label="About five weeks from research to launch, then Book and WhatsApp added to the menu in June."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[10dvi]"
/>
<div class="hidden lg:block lg:mt-[10dvi] col-span-4 lg:col-span-1">
  <div class="hidden lg:block">
    <IconBox><svelte:component this={route} /></IconBox>
  </div>
  <Title label="Roadmap" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" />
</div>
<Journey label="Research" step="1" date="Mar 20 - Mar 27" overide="lg:col-start-1" />
<Journey label="Directions and Design System" step="2" date="Mar 28 - Mar 29" />
<Journey label="Build and CMS" step="3" date="Mar 30 - Apr 10" />
<Journey label="Analytics and SEO" step="4" date="Apr 21 - Apr 23" />
<Journey label="Book and WhatsApp on the Menu" step="5" date="Jun 2" />

<!-- research -->
<div class="col-start-1 mt-[30dvi] lg:mt-[10dvi]">
  <IconBox><svelte:component this={research} /></IconBox>
</div>
<Title
  label="Research"
  text_size="h1"
  sm_col_span="4"
  lg_col_span="2"
  height="h-[30dvi] lg:h-[10dvi]"
  overide="lg:col-start-1 col-start-1"
/>
<div
  class="{borderAll} text-base_sm lg:text-base_lg lg:col-span-2 p-[5dvi] lg:p-[2dvi] col-span-4 lg:h-[10dvi] grid content-center bg-white bg-opacity-70"
>
  <div class="uppercase text-cap_sm lg:text-cap_lg font-bold mb-[2dvi] lg:mb-[0.5dvi]">Process</div>
  <ol
    class="list-decimal list-inside text-base_sm lg:text-base_lg font-bold space-y-[1dvi] lg:space-y-[0.5dvi] mt-[2dvi] lg:mt-0 lg:columns-2"
  >
    <li>Brief and existing content</li>
    <li>Three kinds of visitor</li>
    <li>What goes on each page</li>
    <li>How the home page scrolls</li>
  </ol>
</div>
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-auto">
  <IconBox><svelte:component this={flow1} /></IconBox>
</div>
<Title
  label="First-time Visitor"
  text_size="cap"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[15dvi] lg:h-[5dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="For each kind of visitor I wrote down what they do at each step, and what the design does for them. The home page follows the first-time visitor."
  sm_col_span="4"
  lg_col_span="3"
  text_col="col-span-1"
  height="h-auto lg:h-[5dvi]"
  align="content-center"
/>
{#each explorer as st, i}
  <div class="{borderAll} col-span-4 lg:col-span-1 bg-white bg-opacity-70 flex flex-col justify-between {i === 0 ? 'lg:col-start-1' : ''}">
    <div class="p-[5dvi] lg:p-[2dvi] space-y-[2dvi] lg:space-y-[0.8dvi]">
      <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{st.name}</p>
      <p class="text-base_sm lg:text-base_lg">{st.doing}</p>
      
      <p class="text-base_sm lg:text-base_lg"><b>Design:</b> {st.built}</p>
    </div>
    <div class="self-end">
      <IconBox>
        <p class="text-h2_sm lg:text-h2_lg font-['ringold-sans'] leading-[1] mt-[1.6dvi] lg:mt-[0.4dvi] text-center">{i + 1}</p>
      </IconBox>
    </div>
  </div>
{/each}
<Body
  label="Knows what they want. Book is on the first screen and in the side menu, and goes straight to Fresha."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  heading="true"
  headingText="Returning regular"
  height="h-auto lg:min-h-[8dvi]"
  align="content-center"
  overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]"
/>
<Body
  label="Only comes to buy products. A Shop button stays on every screen and opens the shop."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  heading="true"
  headingText="Shopper"
  height="h-auto lg:min-h-[8dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>

<!-- design -->
<div class="mt-[30dvi] lg:mt-[15dvi] flex w-fit lg:w-full lg:hidden">
  <IconBox><svelte:component this={brush} /></IconBox>
</div>
<Title
  label="Design"
  text_size="h1"
  sm_col_span="4"
  lg_col_span="2"
  height="h-[30dvi] lg:h-[10dvi]"
  overide="lg:col-start-1 lg:mt-[10dvi]"
/>
<div class="mt-[30dvi] lg:mt-[15dvi] lg:flex hidden">
  <IconBox><svelte:component this={brush} /></IconBox>
</div>
<div class="lg:col-span-4 hidden lg:block"></div>
<Title
  label="Directions"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]"
/>
<Body
  label="Five looks for the home page, all in Blown's platinum and black. I chose Cinematic Dark: big photos fill the screen on near-black, the type stays thin, and things move when you tap them."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>
<!-- each direction scrolls through its whole home page in turn, while the block is on screen -->
<div class="col-span-4 grid grid-cols-2 lg:grid-cols-4" use:pageTour>
  {#each directions as d, i}
    <div class="{borderAll} bg-[#050505] {i === 0 ? 'col-span-2 lg:row-span-2' : 'col-span-1'} flex flex-col">
      <div class="relative overflow-hidden {i === 0 ? 'aspect-[16/10] lg:aspect-auto lg:flex-1 lg:min-h-0' : 'aspect-[16/10]'}" data-window>
        <img
          class="dir-page absolute left-0 top-0 block w-full h-auto max-w-none"
          src="/blown/direction-{d.id}-page.webp"
          width={d.w}
          height={d.h}
          alt="{d.name}: the home page, top to bottom"
          loading="lazy"
        />
      </div>
      <div class="{i === 0 ? '' : 'flex-1'} px-[5dvi] py-[3dvi] lg:px-[2dvi] lg:py-[1dvi] flex justify-between items-baseline gap-[2dvi] bg-white">
        <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{d.name}</p>
        {#if i === 0}<p class="text-cap_sm lg:text-cap_lg font-bold uppercase">Chosen</p>{/if}
      </div>
    </div>
  {/each}
</div>
<Title
  label="Design System"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]"
/>
<Body
  label="One typeface, Inter, in three weights. One colour, Blown's platinum, at six strengths on near-black. Every menu, price and button uses only these."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={font} /></IconBox>
</div>
<div
  class="{borderAll} col-span-4 bg-[#080808] text-[#e5e4e2] p-[5dvi] lg:p-[2dvi] grid lg:grid-cols-4 gap-[6dvi] lg:gap-[2dvi] content-center h-auto lg:h-[20dvi]"
  style="font-family: 'inter-variable', 'Inter', sans-serif"
>
  <p class="specimen lg:col-span-3" style="font-weight: 200">
    The Blown Experience.
  </p>
  <div class="space-y-[3dvi] lg:space-y-[1dvi] self-end">
    <p class="text-base_sm lg:text-base_lg"><span style="font-weight: 200">Inter 200</span>, display</p>
    <p class="text-base_sm lg:text-base_lg"><span style="font-weight: 300">Inter 300</span>, body</p>
    <p class="text-base_sm lg:text-base_lg"><span style="font-weight: 500">Inter 500</span>, labels</p>
  </div>
</div>
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={color} /></IconBox>
</div>
<div class="p-[5dvi] lg:p-[2dvi] col-span-4 lg:col-span-1 bg-[#050505] lg:col-start-1 {borderAll} h-[30dvi] lg:h-[20dvi]">
  <p class="text-cap_sm lg:text-cap_lg font-bold text-[#e5e4e2]">#050505</p>
</div>
<div class="col-span-4 lg:col-span-1 grid grid-cols-2 lg:block">
  <div class="p-[5dvi] lg:p-[2dvi] bg-[#080808] {borderAll} h-[30dvi] lg:h-[10dvi]">
    <p class="text-cap_sm lg:text-cap_lg font-bold text-[#e5e4e2]">#080808</p>
  </div>
  <div class="p-[5dvi] lg:p-[2dvi] bg-[#0a0a0a] {borderAll} h-[30dvi] lg:h-[10dvi]">
    <p class="text-cap_sm lg:text-cap_lg font-bold text-[#e5e4e2]">#0A0A0A</p>
  </div>
</div>
<div class="grid grid-cols-6 col-span-4 lg:col-span-2">
  <div class="p-[5dvi] col-span-6 lg:p-[2dvi] bg-[#e5e4e2] {borderAll} h-[30dvi] lg:h-[10dvi]">
    <p class="text-cap_sm lg:text-cap_lg font-bold text-black">#E5E4E2 platinum</p>
  </div>
  {#each platinum as a}
    <div class="{borderAll} bg-[#050505] h-[30dvi] lg:h-[10dvi] flex flex-col">
      <div class="flex-1" style="background: rgba(229, 228, 226, {a / 100})"></div>
      <p class="p-[1.5dvi] lg:p-[0.6dvi] text-cap_sm lg:text-cap_lg font-bold text-[#e5e4e2]">{a}</p>
    </div>
  {/each}
</div>
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={checkList} /></IconBox>
</div>
<div class="{borderAll} col-span-4 lg:col-span-1 lg:col-start-1 bg-black lg:h-[35dvi] flex justify-center">
  <img
    class="w-full h-auto lg:w-auto lg:h-full block"
    src="/blown/services-phone.jpg"
    alt="The services menu on a phone, with Book and WhatsApp pinned under it"
    loading="lazy"
  />
</div>
<div class="col-span-4 lg:col-span-3 grid grid-cols-4 lg:grid-cols-3 lg:grid-rows-[10dvi_1fr] content-start">
  <Title label="The Full Menu With Book and WhatsApp" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-auto min-h-[20dvi] py-[5dvi] lg:py-0 lg:h-full" />
  <Body
    label="More than twenty categories, with prices by hair length or by stylist. Filters narrow it down, and Book and WhatsApp stay under it. 1,580 visitors used the filters, 8,199 times in all."
    sm_col_span="4"
    lg_col_span="2"
    text_col="col-span-1"
    height="h-auto lg:h-full"
    align="content-center"
  />
  <Body
    label="Book is on the first screen. Book and WhatsApp are in the side menu, each salon, the menu and the footer, and Call is in the footer too. In six months: 2,761 taps on Book, 536 on WhatsApp and 69 calls."
    sm_col_span="4"
    lg_col_span="2"
    text_col="col-span-1"
    heading="true"
    headingText="Book in five places"
    height="h-auto lg:h-[15dvi]"
    align="content-center"
  />
</div>

<!-- developing -->
<div class="mt-[30dvi] lg:mt-[15dvi] self-end lg:hidden">
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Title
  label="Developing"
  text_size="h1"
  sm_col_span="4"
  lg_col_span="3"
  height="h-[30dvi] lg:h-[10dvi]"
  overide="lg:mt-[10dvi] bg-white bg-opacity-70"
/>
<div class="mt-[15dvi] lg:mt-[15dvi] lg:flex self-end hidden">
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Body
  label="The CMS is built into the site, so the team edits salons, menus, artists, offers and photos from a phone and publishes in one step."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  height="h-auto lg:h-[15dvi]"
  overide="lg:col-start-1"
/>
<div
  class="{borderAll} col-span-4 lg:col-span-3 stack grid grid-cols-2 lg:grid-cols-4 content-center lg:text-h2_lg p-[5dvi] font-['ringold-sans'] lg:px-[2dvi] gap-x-[4dvi] gap-y-[2dvi] lg:gap-x-[1.5dvi] lg:gap-y-[0.5dvi] lg:h-[15dvi] h-auto bg-white bg-opacity-70"
>
  {#each stack as s}<p>{s}</p>{/each}
</div>



<style>
  .dir-page {
    will-change: transform;
  }
  .specimen {
    font-size: 11dvi;
    line-height: 10.5dvi;
    letter-spacing: -0.02em;
  }
  @media (max-width: 1023px) {
    .stack {
      font-size: 6.5dvi;
      line-height: 6.5dvi;
    }
  }
  @media (min-width: 1024px) {
    .specimen {
      font-size: 5.5dvi;
      line-height: 5.5dvi;
    }
  }
</style>
