<script>
  import Clip from "$lib/components/Clip.svelte";
  // One case page in the site's grid, from plain data (used by the Inland pages).
  // Order follows Blown and BeanWise: header, the work in use, roles, the client's problem, roadmap, research,
  // design, the parts as built, developing. Every picture is a still from the review board, shown whole.
  import { borderAll } from "$lib/commonClasses.js";
  import Journey from "$lib/components/Journey.svelte";
  import Title from "$lib/components/Title.svelte";
  import Body from "$lib/components/Body.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import ExternalLink from "$lib/components/icons/external-link.svelte";
  import brush from "$lib/components/icons/brush.svelte";
  import code from "$lib/components/icons/code.svelte";
  import research from "$lib/components/icons/research.svelte";
  import tie from "$lib/components/icons/tie.svelte";
  import route from "$lib/components/icons/route.svelte";
  import color from "$lib/components/icons/color.svelte";
  import user from "$lib/components/icons/user.svelte";
  import learn from "$lib/components/icons/learn.svelte";

  export let c;

  // a picture's cell width from its shape: phones two to a row (one column on a laptop), screens full width
  // (three columns on a laptop), small close-ups two columns on a laptop
  const span = (im) => {
    if (im.span) return im.span; // set per picture in the case file
    const r = im.w / im.h;
    if (r < 0.8) return "col-span-2 lg:col-span-1";
    if (im.w < 1000) return "col-span-4 lg:col-span-2";
    return "col-span-4 lg:col-span-3";
  };
  const src = (im) => `/inland/${c.dir}/${im.f}.webp`;
  // a picture marked clip plays a recording instead: <f>.mp4 with <f>.webp as its first frame
  const clip = (im) => `/inland/${c.dir}/${im.f}`;
</script>

<div class="col-span-4"></div>

<!-- header -->
<div class="lg:col-span-4 col-span-4 grid grid-cols-2 lg:grid-cols-4 bg-white bg-opacity-70">
  <div class="{borderAll} lg:col-span-4 col-span-2 grid grid-cols-2 lg:grid-cols-4 lg:min-h-[35dvi]">
    <div
      class="flex-col p-[5dvi] py-[10dvi] lg:p-[2dvi] justify-center gap-[4dvi] lg:gap-[1.5dvi] flex col-span-2 lg:col-span-3"
    >
      <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">{c.tags}</div>
      <h1 class="text-h1_sm lg:text-h1_lg font-['ringold-sans']">{c.title}</h1>
      <p class="text-base_sm lg:text-base_lg lg:max-w-[34dvi]">{c.intro}</p>
    </div>
    <div class="h-full flex flex-col justify-end col-span-2 lg:col-span-1 -ml-[1px] lg:ml-0">
      <Title label="Role" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" marginT={true} />
      <Body label={c.role} sm_col_span="2" lg_col_span="1" text_col="col-span-1" height="h-auto lg:min-h-[5dvi]" />
      {#if c.link}
        <a
          href={c.link}
          target="_blank"
          rel="noopener"
          class="{borderAll} group flex items-center justify-between h-[15dvi] lg:h-[5dvi] p-[5dvi] lg:p-[2dvi] bg-white hover:bg-stone-900 hover:text-white transition-all duration-200"
        >
          <span class="text-cap_sm lg:text-cap_lg font-bold uppercase">{c.link.replace(/^https?:\/\//, "")}</span>
          <span class="w-[6dvi] h-[6dvi] lg:w-[1.4dvi] lg:h-[1.4dvi] stroke-[0.1rem]"><ExternalLink /></span>
        </a>
      {/if}
    </div>
  </div>
</div>

<!-- the work in use -->
<div class="col-span-4 grid grid-cols-4 items-start mt-[15dvi] lg:mt-[5dvi]">
  {#each c.lead as im}
    {#if im.clip}
      <Clip src={clip(im)} alt={im.alt} overide={span(im)} ratio="{im.w}/{im.h}" />
    {:else}
      <figure class="{borderAll} {span(im)} bg-stone-100">
        <img class="block w-full h-auto" src={src(im)} width={im.w} height={im.h} alt={im.alt} loading="lazy" />
      </figure>
    {/if}
  {/each}
</div>
{#if c.leadNote}
  <Body label={c.leadNote} sm_col_span="4" lg_col_span="4" text_col="col-span-1" height="h-auto lg:min-h-[5dvi]" align="content-center" />
{/if}

<!-- roles -->
<div class="lg:mt-[5dvi] flex lg:hidden mt-[15dvi] w-fit col-span-4">
  <IconBox><svelte:component this={research} /></IconBox>
  <IconBox><svelte:component this={brush} /></IconBox>
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Title label="Roles" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" overide="lg:mt-[5dvi] lg:col-start-1" />
<div class="lg:mt-[5dvi] lg:flex hidden">
  <IconBox><svelte:component this={research} /></IconBox>
  <IconBox><svelte:component this={brush} /></IconBox>
  <IconBox><svelte:component this={code} /></IconBox>
</div>
{#each c.roles as r, i}
  <Body
    overide={i == 0 ? "lg:col-start-1" : ""}
    label={r.text}
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText={r.label}
    height="h-auto lg:min-h-[10dvi]"
  />
{/each}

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
  class="col-span-4 lg:col-span-2 h-auto lg:min-h-[10dvi] {borderAll} lg:mt-[5dvi] text-base_sm lg:text-base_lg p-[5dvi] lg:p-[2dvi] flex items-center bg-white bg-opacity-70"
>
  <p>{c.problem}</p>
</div>

<!-- roadmap -->
<div class="lg:hidden mt-[30dvi]">
  <IconBox><svelte:component this={route} /></IconBox>
</div>
<Body label={c.roadmapNote} sm_col_span="4" lg_col_span="1" text_col="col-span-1" height="h-auto lg:h-[10dvi]" align="content-center" overide="lg:mt-[10dvi]" />
<div class="lg:mt-[10dvi] col-span-4 lg:col-span-1">
  <div class="hidden lg:block">
    <IconBox><svelte:component this={route} /></IconBox>
  </div>
  <Title label="Roadmap" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" />
</div>
{#each c.roadmap as s, i}
  <Journey label={s.label} step={String(i + 1)} date={s.date} overide={i == 0 ? "lg:col-start-1" : ""} />
{/each}

<!-- research -->
<div class="mt-[30dvi] lg:mt-[15dvi] flex w-fit lg:hidden">
  <IconBox><svelte:component this={research} /></IconBox>
</div>
<Title label="Research" text_size="h1" sm_col_span="4" lg_col_span="2" height="h-[30dvi] lg:h-[10dvi]" overide="lg:col-start-1 lg:mt-[10dvi]" />
<div class="mt-[30dvi] lg:mt-[15dvi] lg:flex hidden">
  <IconBox><svelte:component this={research} /></IconBox>
</div>
<div class="lg:col-span-4 hidden lg:block"></div>
{#if c.research.process}
  <div class="{borderAll} col-span-4 lg:col-span-1 lg:col-start-1 bg-white bg-opacity-70 p-[5dvi] lg:p-[2dvi] mt-[15dvi] lg:mt-[5dvi]">
    <p class="text-cap_sm lg:text-cap_lg font-bold uppercase mb-[2dvi] lg:mb-[0.5dvi]">Process</p>
    <ul class="text-base_sm lg:text-base_lg list-disc pl-[5dvi] lg:pl-[1.2dvi]">
      {#each c.research.process as p}<li>{p}</li>{/each}
    </ul>
  </div>
{/if}
<Body
  label={c.research.text}
  sm_col_span="4"
  lg_col_span={c.research.process ? "2" : "3"}
  text_col="col-span-1"
  height="h-auto"
  align="content-center"
  overide="lg:mt-[5dvi] {c.research.process ? '' : 'lg:col-start-1 mt-[15dvi]'}"
/>
{#each c.research.cards || [] as r, i}
  <Body
    overide={i % 4 == 0 ? "lg:col-start-1" : ""}
    label={r.text}
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText={r.label}
    height="h-auto lg:min-h-[12dvi]"
  />
{/each}

<!-- design -->
<div class="mt-[30dvi] lg:mt-[15dvi] flex w-fit lg:w-full lg:hidden">
  <IconBox><svelte:component this={brush} /></IconBox>
</div>
<Title label="Design" text_size="h1" sm_col_span="4" lg_col_span="2" height="h-[30dvi] lg:h-[10dvi]" overide="lg:col-start-1 lg:mt-[10dvi]" />
<div class="mt-[30dvi] lg:mt-[15dvi] lg:flex hidden">
  <IconBox><svelte:component this={brush} /></IconBox>
</div>
<div class="lg:col-span-4 hidden lg:block"></div>
{#if c.direction}
  <Title label={c.direction.heading} text_size="h2" sm_col_span="4" lg_col_span="1" height="h-auto lg:min-h-[12dvi]" overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]" />
  <Body label={c.direction.text} sm_col_span="4" lg_col_span="2" text_col="col-span-1" height="h-auto lg:min-h-[12dvi]" align="content-center" overide="lg:mt-[5dvi]" />
  <div class="col-span-4 grid grid-cols-4 items-start">
    {#each c.direction.images || [] as im}
      {#if im.clip}
        <Clip src={clip(im)} alt={im.alt} overide={span(im)} ratio="{im.w}/{im.h}" />
      {:else}
        <figure class="{borderAll} {span(im)} bg-stone-100">
          <img class="block w-full h-auto" src={src(im)} width={im.w} height={im.h} alt={im.alt} loading="lazy" />
        </figure>
      {/if}
    {/each}
  </div>
{/if}

<!-- type and colour -->
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={color} /></IconBox>
</div>
<Body label={c.system.text} sm_col_span="4" lg_col_span="2" text_col="col-span-1" heading="true" headingText="Type and colour" height="h-auto lg:min-h-[10dvi]" align="content-center" overide="lg:col-start-1" />
{#each c.system.type as t}
  <div class="{borderAll} col-span-4 lg:col-span-1 bg-white bg-opacity-70 p-[5dvi] lg:p-[2dvi] flex flex-col justify-center gap-[2dvi] lg:gap-[0.6dvi] lg:min-h-[10dvi]">
    <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{t.role}</p>
    <p class="text-h2_sm lg:text-h2_lg" style="font-family: {t.css}">{t.sample}</p>
    <p class="text-base_sm lg:text-base_lg">{t.face}</p>
  </div>
{/each}
<div class="col-span-4 grid grid-cols-2 {c.system.palette.length > 4 ? 'lg:grid-cols-6' : 'lg:grid-cols-4'}">
  {#each c.system.palette as p}
    <div class="{borderAll} col-span-1 h-[25dvi] lg:h-[10dvi] p-[5dvi] lg:p-[2dvi] flex flex-col justify-between" style="background: {p.hex}; color: {p.ink}">
      <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{p.name}</p>
      <div>
        <p class="text-base_sm lg:text-base_lg">{p.use}</p>
        <p class="text-cap_sm lg:text-cap_lg font-bold">{p.hex}</p>
      </div>
    </div>
  {/each}
</div>
{#if c.system.images}
  <div class="col-span-4 grid grid-cols-4 items-start">
    {#each c.system.images as im}
      {#if im.clip}
        <Clip src={clip(im)} alt={im.alt} overide={span(im)} ratio="{im.w}/{im.h}" />
      {:else}
        <figure class="{borderAll} {span(im)} bg-stone-100">
          <img class="block w-full h-auto" src={src(im)} width={im.w} height={im.h} alt={im.alt} loading="lazy" />
        </figure>
      {/if}
    {/each}
  </div>
{/if}

<!-- the parts as built -->
{#each c.parts as part, i}
  <div class="{i == 0 ? 'mt-[30dvi] lg:mt-[15dvi]' : 'mt-[15dvi] lg:mt-[5dvi]'} flex col-start-1 w-fit lg:w-full">
    <IconBox><svelte:component this={user} /></IconBox>
  </div>
  <Title label={part.heading} text_size="h2" sm_col_span="4" lg_col_span="2" height="h-auto lg:min-h-[10dvi]" overide="lg:col-start-1" />
  <Body label={part.text} sm_col_span="4" lg_col_span="2" text_col="col-span-1" height="h-auto lg:min-h-[10dvi]" align="content-center" />
  <div class="col-span-4 grid grid-cols-4 items-start">
    {#each part.images as im}
      {#if im.clip}
        <Clip src={clip(im)} alt={im.alt} overide={span(im)} ratio="{im.w}/{im.h}" />
      {:else}
        <figure class="{borderAll} {span(im)} bg-stone-100">
          <img class="block w-full h-auto" src={src(im)} width={im.w} height={im.h} alt={im.alt} loading="lazy" />
        </figure>
      {/if}
    {/each}
  </div>
{/each}

<!-- developing -->
<div class="mt-[30dvi] lg:mt-[15dvi] self-end lg:hidden">
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Title label="Developing" text_size="h1" sm_col_span="4" lg_col_span="3" height="h-[30dvi] lg:h-[10dvi]" overide="lg:mt-[10dvi] bg-white bg-opacity-70" />
<div class="mt-[15dvi] lg:mt-[15dvi] lg:flex self-end hidden">
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Body label={c.developing} sm_col_span="4" lg_col_span="1" text_col="col-span-1" height="h-auto lg:min-h-[15dvi]" overide="lg:col-start-1" />
<div
  class="{borderAll} col-span-4 lg:col-span-3 stack grid grid-cols-2 lg:grid-cols-4 content-center lg:text-h2_lg p-[5dvi] font-['ringold-sans'] lg:px-[2dvi] gap-x-[4dvi] gap-y-[2dvi] lg:gap-x-[1.5dvi] lg:gap-y-[0.5dvi] h-auto bg-white bg-opacity-70"
>
  {#each c.stack as s}<p>{s}</p>{/each}
</div>

{#if c.close}
  <div class="mt-[30dvi] lg:mt-[10dvi] flex justify-end w-fit lg:w-full">
    <IconBox><svelte:component this={learn} /></IconBox>
  </div>
  <Body label={c.close.text} sm_col_span="4" lg_col_span="2" text_col="col-span-1" heading="true" headingText={c.close.label} height="h-auto lg:min-h-[10dvi]" overide="lg:mt-[10dvi]" />
{/if}

<style>
  @media (max-width: 1023px) {
    .stack {
      font-size: 6.5dvi;
      line-height: 6.5dvi;
    }
  }
</style>
