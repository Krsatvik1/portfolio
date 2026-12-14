<script>
  import "../app.css";
  import ButtonSmall from "$lib/components/ButtonSmall.svelte";
  import { onMount } from "svelte";
  import Modal from "./Modal.svelte";
  import {
    border,
    borderLight,
    borderDark,
    borderAll,
  } from "$lib/commonClasses.js";
  import Header from "./Header.svelte";
  import Navbar from "./Navbar.svelte";
  import { gsap } from "gsap/dist/gsap";

  import { RoughEase } from "gsap/dist/EasePack";

  import { ScrollTrigger } from "gsap/dist/ScrollTrigger";
  import { Observer } from "gsap/dist/Observer";
  import Button from "$lib/components/Button.svelte";
  import Footer from "./Footer.svelte";
  import { navState } from "$lib/store.js";
  import { page } from "$app/stores";

  // Pages that stand on their own, without the site's header, grid and footer
  $: bare = $page.url.pathname.startsWith("/get-keep-working");

  // One canonical address per page: the bare domain (www 308s to it), no trailing slash except the home.
  // Error pages (unknown slugs 404) get none, so a junk URL never claims to be canonical.
  const SITE = "https://krsatvik.xyz";
  $: canonical = SITE + ($page.url.pathname.replace(/\/+$/, "") || "/");

  let NavHeaderAimation = () => {
    if (window.innerWidth >= 1024) {
      document.querySelector(".animation-1a").classList.add("lg:w-[5dvi]");
      document.querySelector(".animation-1a").classList.remove("lg:w-[12dvi]");
    } else {
      document.querySelector(".animation-1a").classList.add("w-[calc(100dvi-15dvi)]");
      document.querySelector(".animation-1a").classList.remove("w-[50dvi]");
    }
    document.querySelector(".animation-1>span").innerHTML = "";
  };
  let NavHeaderAimation_2 = () => {
    if (window.innerWidth >= 1024) {
      document.querySelector(".animation-1a").classList.add("lg:w-[12dvi]");
      document.querySelector(".animation-1a").classList.remove("lg:w-[5dvi]");
    } else {
      document.querySelector(".animation-1a").classList.add("w-[50dvi]");
      document.querySelector(".animation-1a").classList.remove("w-[calc(100dvi-15dvi)]");
    }

    setTimeout(() => {
      document.querySelector(".animation-1>span").innerHTML = "TVIK";
    }, 100);
  };
  function downloadFile() {
      const fileUrl = "/CV_Kumar_Satvik.pdf";
      const link = document.createElement("a");
      link.href = fileUrl;
      link.download = "CV_Kumar_Satvik.pdf";
      link.click();
    }
  onMount(() => {
    if (bare) return;

   


    gsap.registerPlugin(ScrollTrigger, RoughEase, Observer);
    let tl = gsap.timeline();
    if (window.innerWidth >= 1024) {
     tl.to(".animation-1a", {
        ease: "rough",
        scrollTrigger: {
          trigger: ".main",
          start: "top top",
          end: "top top",
          scrub: 0,
          markers: false,
          onEnter: () => NavHeaderAimation(),
          onEnterBack: () => NavHeaderAimation_2(),
        },
      }); 
    }else{
      tl.to(".animation-1a", {
        ease: "rough",
        scrollTrigger: {
          trigger: ".main",
          start: "bottom top",
          end: "bottom top",
          scrub: 0,
          markers: false,
          onEnter: () => NavHeaderAimation(),
          onEnterBack: () => NavHeaderAimation_2(),
        },
      });
    }

    tl.from(".animation-2> div > button", {
      x: "50dvi",
      duration: 10,
      ease: "rough",
      scrollTrigger: {
        trigger: ".main",
        start: "bottom top",
        end: "bottom top",
        scrub: 0,
        markers: false,
      },
    });
  });
</script>
<!-- The site's default icon and link preview. Pages that stand on their own (bare) set their own, so a crawler
     never meets two og:image tags and picks the site's. -->
<svelte:head>
  {#if !bare}
    <link rel="icon" href="/favicon.ico" />
    {#if $page.status === 200}
      <link rel="canonical" href={canonical} />
      <meta property="og:url" content={canonical} />
    {/if}
    <meta property="og:type" content="website" />
    <meta property="og:image" content="https://krsatvik.xyz/og.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Kumar Satvik" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:image" content="https://krsatvik.xyz/og.jpg" />
  {/if}
</svelte:head>
{#if bare}
<slot />
{:else}
<div class="hidden col-span-1 col-span-2 col-span-3 col-span-4 lg:col-span-1 lg:col-span-2 lg:col-span-3 lg:col-span-4"></div>
<div
  class="flex animation-2 w-[calc(100%)] overflow-y-visible sticky top-0 left-0 justify-between z-50 -mb-[1px]"
>
  <div
    class="{borderAll} h-[15dvi] w-[50dvi] lg:h-[5dvi] transition-all duration-200 animation-1a text-h1 lg:w-[12dvi] font-['ringold-sans'] text-white bg-stone-900 justify-center items-center inline-flex"
  >
    <div
      class="leading-[1] animation-1 mt-[1dvi] lg:mt-[0.6dvi] text-h2_sm lg:text-h2_lg"
    >
      SA<span class="lg:inline hidden">TVIK</span><span class="lg:hidden inline"
        >TVIK</span
      >
    </div>
  </div>
  <div
    class="h-[calc(15dvi+1px)] lg:h-[calc(5dvi+1px)] w-[calc(15dvi)] lg:w-[5dvi] overflow-hidden"
  >
    <ButtonSmall label="CV" onClick={downloadFile}  logo=False sticky={true}>
  
    </ButtonSmall>
  </div>
</div>

<div class="relative px-[10dvi] lg:px-[5dvi] grid lg:grid-cols-4 grid-cols-2">
  <Header />
  <div
    class="grid relative lg:col-span-4 col-span-2 lg:grid-cols-4 grid-cols-2"
  >
    <Navbar />
    <!-- -1px: the first box's top line hides under the tabs, whose own bottom line stays the one line -->
    <div
      class="grid relative lg:col-span-4 col-span-2 lg:grid-cols-4 grid-cols-2 -mt-[1px]"
    >
      <slot />
    </div>
    <Footer />
  </div>
  <div
    class="px-[10dvi] lg:px-[5dvi] top-0 -z-10 left-0 fixed w-full h-[100dvh]"
  >
    <div
      class="grid-cols-2 lg: lg:grid-cols-4 grid h-full justify-stretch relative item"
    >
      <div class="{border} {borderLight}"></div>
      <div class="{border} {borderLight}"></div>
      <div class="{border} lg:block hidden {borderLight}"></div>
      <div class="{border} lg:block hidden {borderLight}"></div>
    </div>
  </div>
</div>
<div class="absolute z-50 top-0 left-0">
  <Modal />
</div>
{/if}
