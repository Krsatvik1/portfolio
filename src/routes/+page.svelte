<script>
  // Who the site is about, for search engines. sameAs: his public profiles (the footer's three plus Instagram and X).
  const PERSON = {
    "@context": "https://schema.org",
    "@type": "Person",
    name: "Kumar Satvik",
    url: "https://krsatvik.xyz/",
    image: "https://krsatvik.xyz/og.jpg",
    sameAs: [
      "https://www.instagram.com/kr.satvik/",
      "https://x.com/krsatvik",
      "https://www.behance.net/kumarsatvik",
      "https://www.linkedin.com/in/kumar-satvik-8b35b8202/",
      "https://github.com/Krsatvik1",
    ],
  };
  import WorkItem from "./WorkItem.svelte";
  import WorkCarousel from "$lib/components/WorkCarousel.svelte";
  import { lazyVideo } from "$lib/lazyVideo.js";
  import { work } from "$lib/work.js";
  import Title from "$lib/components/Title.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import brush from "$lib/components/icons/brush.svelte";
  import code from "$lib/components/icons/code.svelte";
  import research from "$lib/components/icons/research.svelte";
  import manager from "$lib/components/icons/manager.svelte";
  import Eye from "$lib/components/icons/eye.svelte";
  import Web from "$lib/components/icons/web.svelte";
  import WebCode from "$lib/components/icons/webCode.svelte";
  import ai from "$lib/components/icons/ai.svelte";
  import learn from "$lib/components/icons/learn.svelte";
  import { borderAll } from "$lib/commonClasses.js";
  import massiveworks from "$lib/images/massiveworks/cover.webm";
  import parth from "$lib/images/parth/cover.webm";
  import adConept from "$lib/images/adconcept/cover.webm";
  import vr from "$lib/images/vr/cover.webm";

  function createMouseInteraction() {
    let sectionRef = null;
    let animateRef = null;
    let isMouseOver = false;
    let animationFrameId = null;

    function mapValue(value, inMin, inMax, outMin, outMax) {
      return ((value - inMin) / (inMax - inMin)) * (outMax - outMin) + outMin;
    }

    function handleMouseMove(event) {
      if (!isMouseOver || !sectionRef || !animateRef) return;

      if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
      }

      animationFrameId = requestAnimationFrame(() => {
        const rect = sectionRef.getBoundingClientRect();
        const x = event.clientX - rect.left;
        const y = event.clientY - rect.top;

        const limitX = mapValue(x, 0, animateRef.offsetWidth, -20, 20);
        const limitY = mapValue(y, 0, animateRef.offsetHeight, -20, 20);

        animateRef.style.transform = `translate(${limitX}px, ${limitY}px)`;
        animateRef.style.opacity = "1";
        animateRef.style.border = "1px solid #000000";
      });
    }

    function handleMouseOut() {
      isMouseOver = false;
      if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
      }
      if (animateRef) {
        animateRef.style.opacity = "1";
        animateRef.style.transform = "translate(0px, 0px)";
        animateRef.style.transition = "transform 0.1s, opacity 0.5s";
      }
    }

    return {
      bind: (section, animate) => {
        sectionRef = section;
        animateRef = animate;
      },
      mouseover: () => {
        isMouseOver = true;
      },
      mouseout: handleMouseOut,
      mousemove: handleMouseMove,
    };
  }

  const beanwiseInteraction = createMouseInteraction();
  const blownInteraction = createMouseInteraction();
  const digitalIntakeInteraction = createMouseInteraction();
  // the Inland Power work: the website as its own section, the two staff apps side by side under it
  const inlandApps = [
    { href: "/inland-gate-pass", title: "INLAND GATE PASS: ONE PASS PER CREW", tags: "Web App / Gate Pass / QR / Live", img: "/work/inland-gate-pass.webp", clip: true, alt: "The department head reads a crew's gate pass request, marks protective equipment and approves all three" },
    { href: "/inland-compliance", title: "INLAND COMPLIANCE: LEGAL DUTIES SET UP ONCE", tags: "Web App / Legal Duties / Approvals", img: "/work/inland-compliance.webp", clip: true, alt: "The compliance lead builds a legal duty as steps on the canvas, each with who does it, ending in the head's approval" },
  ].map((a) => ({ ...a, ia: createMouseInteraction(), sec: null, anim: null }));
  const inlandInteraction = createMouseInteraction();
  let inlandSectionRef;
  let inlandAnimateRef;
  const invstTradeInteraction = createMouseInteraction();
  const britInfotechInteraction = createMouseInteraction();
  const massiveWorksInteraction = createMouseInteraction();
  const parthInteraction = createMouseInteraction();
  const creativeCodingInteraction = createMouseInteraction();
  const zineInteraction = createMouseInteraction();
  const adConceptInteraction = createMouseInteraction();
  const vrInteraction = createMouseInteraction();

  let beanwiseSectionRef;
  let beanwiseAnimateRef;
  let blownSectionRef;
  let blownAnimateRef;
  let digitalIntakeSectionRef;
  let digitalIntakeAnimateRef;
  let invstTradeSectionRef;
  let invstTradeAnimateRef;
  let britInfotechSectionRef;
  let britInfotechAnimateRef;
  let massiveWorksSectionRef;
  let massiveWorksAnimateRef;
  let parthSectionRef;
  let parthAnimateRef;
  let creativeCodingSectionRef;
  let creativeCodingAnimateRef;
  let zineSectionRef;
  let zineAnimateRef;
  let adConceptSectionRef;
  let adConceptAnimateRef;
  let vrSectionRef;
  let vrAnimateRef;
</script>

<svelte:head>
  <title>KUMAR SATVIK</title>
  <meta name="description" content="Kumar Satvik designs and builds websites and digital products." />
  <meta property="og:title" content="Kumar Satvik" />
  <meta property="og:description" content="Kumar Satvik designs and builds websites and digital products." />
  {@html `<script type="application/ld+json">${JSON.stringify(PERSON)}</script>`}
</svelte:head>

<WorkCarousel items={work} />

<Title
  label="Product Design / Development"
  text_size="h1"
  height="h-[45dvi] lg:h-[15dvi]"
  overide="mt-[30dvi] lg:mt-[10dvi] lg:col-span-4 col-span-4"
/>

<a
  href="/beanwise"
  bind:this={beanwiseSectionRef}
  on:mouseover={() => {
    beanwiseInteraction.mouseover();
    beanwiseInteraction.bind(beanwiseSectionRef, beanwiseAnimateRef);
  }}
  on:mouseout={beanwiseInteraction.mouseout}
  on:mousemove={beanwiseInteraction.mousemove}
  on:focus={beanwiseInteraction.mouseover}
  on:blur={beanwiseInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <!-- as tall as the title box and the icon row beside it -->
  <div class="{borderAll} lg:h-[35dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden flex items-center justify-center">
      <!-- the course site in a hairline laptop, drawn like Blown's -->
      <div class="w-[78%] lg:w-[68%] group-hover:scale-[1.06] transition-all duration-200">
        <div class="border border-stone-900 border-b-0 rounded-t-[1.6dvi] lg:rounded-t-[0.7dvi] p-[2dvi] pb-[2.4dvi] lg:p-[0.7dvi] lg:pb-[0.9dvi] bg-white">
          <video
            class="block w-full aspect-video object-cover border border-stone-900 bg-[#f1f1f1]"
            muted
            loop
            playsinline
            preload="none"
            poster="/beanwise/desk-home.webp"
            data-src="/beanwise/desk-home.mp4"
            aria-label="The BeanWise home page on a laptop, scrolling through its courses"
            use:lazyVideo
          ></video>
        </div>
        <div class="relative -mx-[3.2%] h-[2dvi] lg:h-[0.8dvi] border border-stone-900 rounded-b-[1.6dvi] lg:rounded-b-[0.7dvi] bg-white">
          <span class="absolute left-1/2 -translate-x-1/2 -top-px w-[14%] h-[45%] border border-t-0 border-stone-900 rounded-b-[0.6dvi]"></span>
        </div>
      </div>
    </div>
  </div>
  <div>
    <div class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[30dvi] bg-white">
      <div class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"></div>
      <div
        bind:this={beanwiseAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">2026</div>
        <div class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']">
          BEANWISE: A COFFEE SCHOOL READY TO SELL ITS OWN SEATS
        </div>
        <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">Website / Booking / Office App</div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={research} />
      </IconBox>
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>
<a
  href="/blown"
  bind:this={blownSectionRef}
  on:mouseover={() => {
    blownInteraction.mouseover();
    blownInteraction.bind(blownSectionRef, blownAnimateRef);
  }}
  on:mouseout={blownInteraction.mouseout}
  on:mousemove={blownInteraction.mousemove}
  on:focus={blownInteraction.mouseover}
  on:blur={blownInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="order-2 lg:order-1">
    <div class="flex w-full justify-end">
      <IconBox>
        <svelte:component this={research} />
      </IconBox>
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[25dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={blownAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2026
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          BLOWN: SITE THAT FEELS LUXURIOUS
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          Website / CMS / Analytics / Live
        </div>
      </div>
    </div>
  </div>
  <div class="{borderAll} lg:h-[30dvi] h-[75dvi] order-2 lg:order-2 bg-white">
    <div class="h-full w-full overflow-hidden flex items-center justify-center">
      <!-- the live site in a hairline laptop, drawn like the story on /blown -->
      <div class="w-[78%] lg:w-[68%] group-hover:scale-[1.06] transition-all duration-200">
        <div class="border border-stone-900 border-b-0 rounded-t-[1.6dvi] lg:rounded-t-[0.7dvi] p-[2dvi] pb-[2.4dvi] lg:p-[0.7dvi] lg:pb-[0.9dvi] bg-white">
          <video
            class="block w-full aspect-video object-cover border border-stone-900 bg-black"
            muted
            loop
            playsinline
            preload="none"
            poster="/blown/desk-home.webp"
            data-src="/blown/desk-home.mp4"
            aria-label="Blown's home page on a laptop, scrolling from the first screen to the salons"
            use:lazyVideo
          ></video>
        </div>
        <div class="relative -mx-[3.2%] h-[2dvi] lg:h-[0.8dvi] border border-stone-900 rounded-b-[1.6dvi] lg:rounded-b-[0.7dvi] bg-white">
          <span class="absolute left-1/2 -translate-x-1/2 -top-px w-[14%] h-[45%] border border-t-0 border-stone-900 rounded-b-[0.6dvi]"></span>
        </div>
      </div>
    </div>
  </div>
</a>
<a
  href="/inland-power"
  bind:this={inlandSectionRef}
  on:mouseover={() => {
    inlandInteraction.mouseover();
    inlandInteraction.bind(inlandSectionRef, inlandAnimateRef);
  }}
  on:mouseout={inlandInteraction.mouseout}
  on:mousemove={inlandInteraction.mousemove}
  on:focus={inlandInteraction.mouseover}
  on:blur={inlandInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="{borderAll} lg:h-[35dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden flex items-center justify-center">
      <!-- the live site in a hairline laptop, drawn like Blown's -->
      <div class="w-[78%] lg:w-[68%] group-hover:scale-[1.06] transition-all duration-200">
        <div class="border border-stone-900 border-b-0 rounded-t-[1.6dvi] lg:rounded-t-[0.7dvi] p-[2dvi] pb-[2.4dvi] lg:p-[0.7dvi] lg:pb-[0.9dvi] bg-white">
          <video
            class="block w-full aspect-video object-cover object-top border border-stone-900 bg-[#F0F5FB]"
            muted
            loop
            playsinline
            preload="none"
            poster="/work/inland-power.webp"
            data-src="/work/inland-power.mp4"
            aria-label="Inland Power's home page on a laptop, then the menu to the thermal plant page and to reports"
            use:lazyVideo
          ></video>
        </div>
        <div class="relative -mx-[3.2%] h-[2dvi] lg:h-[0.8dvi] border border-stone-900 rounded-b-[1.6dvi] lg:rounded-b-[0.7dvi] bg-white">
          <span class="absolute left-1/2 -translate-x-1/2 -top-px w-[14%] h-[45%] border border-t-0 border-stone-900 rounded-b-[0.6dvi]"></span>
        </div>
      </div>
    </div>
  </div>
  <div>
    <div class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[30dvi] bg-white">
      <div class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"></div>
      <div
        bind:this={inlandAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">2026</div>
        <div class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']">
          INLAND POWER: ONE SITE IN TWO LANGUAGES
        </div>
        <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">Website / CMS / Hindi / Live</div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={research} />
      </IconBox>
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>
<div class="col-span-4 grid lg:grid-cols-2 mt-[15dvi] lg:mt-[5dvi] gap-y-[15dvi] lg:gap-y-0">
  {#each inlandApps as a}
    <a
      href={a.href}
      bind:this={a.sec}
      on:mouseover={() => {
        a.ia.mouseover();
        a.ia.bind(a.sec, a.anim);
      }}
      on:mouseout={a.ia.mouseout}
      on:mousemove={a.ia.mousemove}
      on:focus={a.ia.mouseover}
      on:blur={a.ia.mouseover}
      class="grid group"
    >
      <!-- the clip sits inside the box, so the box keeps its right and bottom lines -->
      <div class="{borderAll} bg-[#F0F5FB] aspect-video">
        <div class="absolute inset-0 overflow-hidden">
          {#if a.clip}
            <video
              class="block w-full h-full object-cover group-hover:scale-[1.06] transition-all duration-200"
              muted
              loop
              playsinline
              preload="none"
              poster={a.img}
              data-src={a.img.replace(".webp", ".mp4")}
              aria-label={a.alt}
              use:lazyVideo
            ></video>
          {:else}
            <img
              class="block w-full h-full object-cover group-hover:scale-[1.06] transition-all duration-200"
              src={a.img}
              alt={a.alt}
              width="1280"
              height="720"
              loading="lazy"
            />
          {/if}
        </div>
      </div>
      <div class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[20dvi] bg-white">
        <div class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"></div>
        <div
          bind:this={a.anim}
          class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
        >
          <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">2026</div>
          <div class=" text-stone-900 pt-[0.7dvi] text-h2_sm lg:text-h2_lg font-normal font-['ringold-sans']">{a.title}</div>
          <div class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase">{a.tags}</div>
        </div>
      </div>
    </a>
  {/each}
</div>
<a
  href="/digital-intake-and-assessment-platform"
  bind:this={digitalIntakeSectionRef}
  on:mouseover={() => {
    digitalIntakeInteraction.mouseover();
    digitalIntakeInteraction.bind(
      digitalIntakeSectionRef,
      digitalIntakeAnimateRef
    );
  }}
  on:mouseout={digitalIntakeInteraction.mouseout}
  on:mousemove={digitalIntakeInteraction.mousemove}
  on:focus={digitalIntakeInteraction.mouseover}
  on:blur={digitalIntakeInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="{borderAll} lg:h-[40dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden">
      <enhanced:img
        class="object-contain mx-auto group-hover:scale-[1.1] transition-all duration-200 h-full"
        src="$lib/images/clinical/cover.jpg"
        alt="Type System"
      />
    </div>
  </div>
  <div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[35dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"
      ></div>

      <div
        bind:this={digitalIntakeAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2024
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          DIGITAL INTAKE AND ASSESSMENT PLATFORM
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          UI UX / WEBAPP / NDA
        </div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={research} />
      </IconBox>
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>
<a
  href="/invst-trade-simulator"
  bind:this={invstTradeSectionRef}
  on:mouseover={() => {
    invstTradeInteraction.mouseover();
    invstTradeInteraction.bind(invstTradeSectionRef, invstTradeAnimateRef);
  }}
  on:mouseout={invstTradeInteraction.mouseout}
  on:mousemove={invstTradeInteraction.mousemove}
  on:focus={invstTradeInteraction.mouseover}
  on:blur={invstTradeInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="order-2 lg:order-1">
    <div class="flex w-full justify-end">
      <IconBox>
        <svelte:component this={research} />
      </IconBox>
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
    </div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[25dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={invstTradeAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2023
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          INVST: TRADE SIMULATOR
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          MOBILE APP / UI Animation / CLASSROOM ASSIGNMENT
        </div>
      </div>
    </div>
  </div>
  <div class="{borderAll} lg:h-[30dvi] h-[75dvi] order-2 lg:order-2">
    <div class="h-full w-full overflow-hidden">
      <enhanced:img
        class="object-cover mx-auto group-hover:scale-[1.1] transition-all duration-200 h-full"
        src="$lib/images/invst/cover.jpg"
        alt="Type System"
      />
    </div>
  </div>
</a>

<Title
  label="Web Development"
  text_size="h1"
  height="h-[45dvi] lg:h-[15dvi]"
  overide="mt-[30dvi] lg:mt-[10dvi] lg:col-span-4 col-span-4"
/>
<a
  href="https://britinfotech.com/"
  bind:this={britInfotechSectionRef}
  on:mouseover={() => {
    britInfotechInteraction.mouseover();
    britInfotechInteraction.bind(
      britInfotechSectionRef,
      britInfotechAnimateRef
    );
  }}
  on:mouseout={britInfotechInteraction.mouseout}
  on:mousemove={britInfotechInteraction.mousemove}
  on:focus={britInfotechInteraction.mouseover}
  on:blur={britInfotechInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <!-- on a phone the cell takes the film's 16:9, so the site's headline is never cut -->
  <div class="{borderAll} lg:h-[25dvi] aspect-video lg:aspect-auto bg-white">
    <div class="h-full w-full overflow-hidden">
      <video
        class="object-cover object-left-top origin-top-left mx-auto transition-all duration-200 w-full h-full"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-britinfotech.webp"
        data-src="/work/home-britinfotech.mp4"
        aria-hidden="true"
        use:lazyVideo
      ></video>
    </div>
  </div>
  <div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[20dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={britInfotechAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2023
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Britinfotech
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          UI Animation / Project Management / Web Development / Live
        </div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={manager} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>
<a
  href="https://massiveworks.krsatvik.xyz/"
  bind:this={massiveWorksSectionRef}
  on:mouseover={() => {
    massiveWorksInteraction.mouseover();
    massiveWorksInteraction.bind(
      massiveWorksSectionRef,
      massiveWorksAnimateRef
    );
  }}
  on:mouseout={massiveWorksInteraction.mouseout}
  on:mousemove={massiveWorksInteraction.mousemove}
  on:focus={massiveWorksInteraction.mouseover}
  on:blur={massiveWorksInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="order-2 lg:order-1">
    <div class="flex w-full justify-end">
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[25dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-0 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={massiveWorksAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2023
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Portfolio for Massive Works
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          UI Animation / Web Development / CMS
        </div>
      </div>
    </div>
  </div>
  <div class="{borderAll} lg:h-[30dvi] h-[75dvi] order-2 lg:order-2">
    <div class="h-full w-full overflow-hidden">
      <video
        class="object-cover object-center origin-top-left mx-auto transition-all duration-200 h-full"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-massive-works.webp"
        data-src={massiveworks}
        aria-hidden="true"
        use:lazyVideo
      ></video>
    </div>
  </div>
</a>
<a
  href="https://parthsuratwala.com/"
  bind:this={parthSectionRef}
  on:mouseover={() => {
    parthInteraction.mouseover();
    parthInteraction.bind(parthSectionRef, parthAnimateRef);
  }}
  on:mouseout={parthInteraction.mouseout}
  on:mousemove={parthInteraction.mousemove}
  on:focus={parthInteraction.mouseover}
  on:blur={parthInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="{borderAll} lg:h-[25dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden bg-black">
      <video
        class="object-cover object-center origin-top-left mx-auto transition-all duration-200 h-full"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-parth.webp"
        data-src={parth}
        aria-hidden="true"
        use:lazyVideo
      ></video>
    </div>
  </div>
  <div>
    <div
      class="{borderAll} text-stone-900 relative transition-all duration-500 block h-[60dvi] lg:h-[20dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-10 duration-500 w-full absolute bottom-0 left-0"
      ></div>

      <div
        bind:this={parthAnimateRef}
        class="px-[5dvi] relative z-10 lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex bg-white"
      >
        <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">2023</div>
        <div
          class="pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Portfolio for Parth
        </div>
        <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">
          UI Animation / Web Development / CMS / Live
        </div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>

<Title
  label="Visual Design"
  text_size="h1"
  height="h-[45dvi] lg:h-[15dvi]"
  overide="mt-[30dvi] lg:mt-[10dvi] lg:col-span-4 col-span-4"
/>
<a
  href="https://www.behance.net/gallery/213525891/Understanding-VR"
  bind:this={vrSectionRef}
  on:mouseover={() => {
    vrInteraction.mouseover();
    vrInteraction.bind(vrSectionRef, vrAnimateRef);
  }}
  on:mouseout={vrInteraction.mouseout}
  on:mousemove={vrInteraction.mousemove}
  on:focus={vrInteraction.mouseover}
  on:blur={vrInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="order-2 lg:order-1 min-w-0">
    <div class="flex w-full justify-end">
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[25dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-10 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={vrAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] w-full max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2024
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Understanding VR
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          VR and UX / Unity / Classroom Assignment
        </div>
      </div>
    </div>
  </div>
  <div class="{borderAll} lg:h-[30dvi] h-[75dvi] order-2 lg:order-2">
    <div class="h-full w-full overflow-hidden">
      <video
        class="relative -top-px object-cover object-top-left origin-top-left mx-auto transition-all duration-200 h-[calc(100%+1px)] w-full lg:h-[34dvi] lg:w-auto"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-vr.webp"
        data-src={vr}
        aria-hidden="true"
        use:lazyVideo
      ></video>
    </div>
  </div>
</a>
<a
  href="https://www.behance.net/gallery/193824279/Creative-Coding-Designers-Guider"
  bind:this={creativeCodingSectionRef}
  on:mouseover={() => {
    creativeCodingInteraction.mouseover();
    creativeCodingInteraction.bind(
      creativeCodingSectionRef,
      creativeCodingAnimateRef
    );
  }}
  on:mouseout={creativeCodingInteraction.mouseout}
  on:mousemove={creativeCodingInteraction.mousemove}
  on:focus={creativeCodingInteraction.mouseover}
  on:blur={creativeCodingInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="{borderAll} lg:h-[40dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden">
      <!-- the publication's spreads, one every 1.5 s -->
      <video
        class="object-cover origin-top-left mx-auto group-hover:scale-[1.1] transition-all duration-200 h-full w-full"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-creative-coding.webp"
        data-src="/work/home-creative-coding.mp4"
        aria-label="Spreads from Creative Coding, a designer's guide"
        use:lazyVideo
      ></video>
    </div>
  </div>
  <div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[75dvi] lg:h-[35dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-10 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={creativeCodingAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2024
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Creative Coding - Designer's Guide
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          Publication / Creative Coding / Classroom Assignment
        </div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={code} />
      </IconBox>
    </div>
  </div>
</a>

<a
  href="https://www.behance.net/gallery/207261611/Zine-Art-Deco-Movement"
  bind:this={zineSectionRef}
  on:mouseover={() => {
    zineInteraction.mouseover();
    zineInteraction.bind(zineSectionRef, zineAnimateRef);
  }}
  on:mouseout={zineInteraction.mouseout}
  on:mousemove={zineInteraction.mousemove}
  on:focus={zineInteraction.mouseover}
  on:blur={zineInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="order-2 lg:order-1">
    <div class="flex w-full justify-end">
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
      <IconBox>
        <svelte:component this={learn} />
      </IconBox>
    </div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[25dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-10 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div
        bind:this={zineAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2022
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Zine: Art Deco Movement
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          Art History / Publication / Classroom Assignment
        </div>
      </div>
    </div>
  </div>
  <div class="{borderAll} lg:h-[30dvi] h-[75dvi] order-2 lg:order-2">
    <div class="h-full w-full overflow-hidden">
      <enhanced:img
        class="object-cover mx-auto group-hover:scale-[1.1] transition-all duration-200 h-full"
        src="$lib/images/zine/cover.png"
        alt="Type System"
      />
    </div>
  </div>
</a>
<a
  href="https://www.behance.net/gallery/170368281/Ad-Concept-for-NOTO"
  bind:this={adConceptSectionRef}
  on:mouseover={() => {
    adConceptInteraction.mouseover();
    adConceptInteraction.bind(adConceptSectionRef, adConceptAnimateRef);
  }}
  on:mouseout={adConceptInteraction.mouseout}
  on:mousemove={adConceptInteraction.mousemove}
  on:focus={adConceptInteraction.mouseover}
  on:blur={adConceptInteraction.mouseover}
  class="col-span-4 mt-[15dvi] lg:mt-[5dvi] lg:grid-cols-2 grid group"
>
  <div class="{borderAll} lg:h-[40dvi] h-[75dvi] bg-white">
    <div class="h-full w-full overflow-hidden">
      <video
        class="object-cover object-center origin-top-left mx-auto transition-all duration-200 h-full"
        muted
        loop
        playsinline
        preload="none"
        data-poster="/work/home-noto.webp"
        data-src={adConept}
        aria-hidden="true"
        use:lazyVideo
      ></video>
    </div>
  </div>
  <div>
    <div
      class="{borderAll} relative block bg-opacity-70 h-[60dvi] lg:h-[35dvi] bg-white"
    >
      <div
        class="bg-black h-full transition-all z-10 duration-500 w-full absolute bottom-0 left-0"
      ></div>
      <div bind:this={adConceptAnimateRef}
        class="px-[5dvi] lg:px-[2dvi] max-w-[80dvi] flex-col justify-center h-full items-start gap-[4dvi] lg:gap-[1.5dvi] inline-flex relative z-10 bg-white"
      >
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          2023
        </div>
        <div
          class=" text-stone-900 pt-[0.7dvi] text-h1_sm lg:text-h1_lg font-normal font-['ringold-sans']"
        >
          Ad Concept for NOTO
        </div>
        <div
          class=" text-stone-900 text-cap_sm lg:text-cap_lg font-bold uppercase"
        >
          Market Research / Ad Design / Classroom Assignment
        </div>
      </div>
    </div>
    <div class="flex w-fit">
      <IconBox>
        <svelte:component this={brush} />
      </IconBox>
    </div>
  </div>
</a>
