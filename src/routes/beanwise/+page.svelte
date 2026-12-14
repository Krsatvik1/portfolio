<script>
  import { borderAll } from "$lib/commonClasses.js";
  import Journey from "$lib/components/Journey.svelte";
  import Title from "$lib/components/Title.svelte";
  import Body from "$lib/components/Body.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import Clip from "$lib/components/Clip.svelte";
  import brush from "$lib/components/icons/brush.svelte";
  import code from "$lib/components/icons/code.svelte";
  import research from "$lib/components/icons/research.svelte";
  import tie from "$lib/components/icons/tie.svelte";
  import route from "$lib/components/icons/route.svelte";
  import color from "$lib/components/icons/color.svelte";
  import font from "$lib/components/icons/font.svelte";
  import user from "$lib/components/icons/user.svelte";
  import building from "$lib/components/icons/building.svelte";
  import learn from "$lib/components/icons/learn.svelte";
  import ExternalLink from "$lib/components/icons/external-link.svelte";

  // Orange & Teal's palette, from the BeanWise brand book (p03)
  const palette = [
    { hex: "#F1F1F1", name: "Paper", ink: "#262626" },
    { hex: "#E2D6CF", name: "Cream", ink: "#262626" },
    { hex: "#FFCFA8", name: "Warm cream", ink: "#262626" },
    { hex: "#D02128", name: "Red", ink: "#F1F1F1" },
    { hex: "#AB4600", name: "Rust", ink: "#F1F1F1" },
    { hex: "#412715", name: "Espresso", ink: "#F1F1F1" },
    { hex: "#291305", name: "Deep espresso", ink: "#F1F1F1" },
    { hex: "#262626", name: "Ink", ink: "#F1F1F1" },
  ];
  const stack = ["Next.js", "React", "Postgres", "Razorpay", "AWS SES", "Web Push", "GSAP", "Framer Motion"];
</script>

<svelte:head>
  <title>KUMAR SATVIK | BeanWise</title>
  <meta
    name="description"
    content="BeanWise: a course site and a booking system for a coffee school in Bengaluru. Designed and built by Kumar Satvik."
  />
  <meta property="og:title" content="BeanWise, by Kumar Satvik" />
  <meta
    property="og:description"
    content="A course site and a booking system for a coffee school in Bengaluru: people pick a date and pay, the office sees who is coming."
  />
</svelte:head>

<div class="col-span-4"></div>

<!-- header -->
<div class="lg:col-span-4 col-span-4 grid grid-cols-2 lg:grid-cols-4 bg-white bg-opacity-70">
  <div class="{borderAll} lg:col-span-4 col-span-2 grid grid-cols-2 lg:grid-cols-4 lg:h-[35dvi]">
    <div
      class="flex-col p-[5dvi] py-[10dvi] lg:p-[2dvi] justify-center gap-[4dvi] lg:gap-[1.5dvi] flex col-span-2 lg:col-span-3"
    >
      <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">Website / Booking / Office Studio</div>
      <div class="text-h1_sm lg:text-h1_lg font-['ringold-sans']">BeanWise: A Coffee School That Sells Its Own Seats</div>
      <p class="text-base_sm lg:text-base_lg lg:max-w-[34dvi]">
        BeanWise runs small coffee classes in its own lab in Bengaluru. I designed and built their course site, then
        the booking system behind it: people pick a date and pay for their seat, and the office sees who is coming.
        The brand came from Orange & Teal; my job was to make it work on a screen.
      </p>
    </div>
    <div class="h-full flex flex-col justify-end col-span-2 lg:col-span-1">
      <Title label="Team" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" marginT={true} />
      <Body
        label="Solo design and build. Brand by Orange & Teal."
        sm_col_span="2"
        lg_col_span="1"
        text_col="col-span-1"
        height="h-auto lg:h-[5dvi]"
        align="content-center"
      />
      <a
        href="https://beanwiseacademy.com"
        target="_blank"
        rel="noopener"
        class="{borderAll} group flex items-center justify-between h-[15dvi] lg:h-[5dvi] p-[5dvi] lg:p-[2dvi] bg-white hover:bg-stone-900 hover:text-white transition-all duration-200"
      >
        <span class="text-cap_sm lg:text-cap_lg font-bold uppercase">beanwiseacademy.com</span>
        <span class="w-[6dvi] h-[6dvi] lg:w-[1.4dvi] lg:h-[1.4dvi] stroke-[0.1rem]"><ExternalLink /></span>
      </a>
    </div>
  </div>
</div>

<!-- the site in use -->
<Clip
  src="/beanwise/courses"
  alt="The courses page on a laptop: each course on sale with its next date and the seats left"
  overide="col-span-4 lg:col-span-3 aspect-[16/10] lg:aspect-auto lg:h-[42dvi] mt-[15dvi] lg:mt-[5dvi]"
/>
<Clip
  src="/beanwise/home"
  alt="The home page on a phone: Become BeanWise, the red See our new courses button, and the mascot"
  overide="col-span-2 lg:col-span-1 aspect-[640/1168] lg:aspect-auto lg:h-[42dvi] lg:mt-[5dvi]"
/>
<Clip
  src="/beanwise/course"
  alt="A course page on a phone, scrolling to its dates"
  overide="col-span-2 aspect-[640/1168] lg:hidden"
/>
<p class="col-span-4 lg:col-span-2 lg:col-start-1 py-[3dvi] lg:py-[0.8dvi] text-cap_sm lg:text-cap_lg font-bold uppercase text-stone-500">
  Recordings of the built booking version, on sample people. Not released yet.
</p>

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
  label="Sized the market and mapped who takes a coffee class, then scoped booking with the client: BeanWise takes the payment itself, nobody scans a ticket, and the office only records what it did."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Researcher"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Took Orange & Teal's brand book to the web: the course site, a five-question course finder, the checkout and the ticket, and a quieter studio for the office. The booking deck was designed in Paper and approved on 19 August."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Designer"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Built it in Next.js on Postgres, with Razorpay payments, sign-in by emailed code, reminders and push alerts, in seven rounds with review and QA after each."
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
  class="col-span-4 lg:col-span-2 h-auto lg:min-h-[10dvi] {borderAll} lg:mt-[5dvi] text-base_sm lg:text-base_lg p-[5dvi] lg:p-[2dvi] flex items-center bg-white bg-opacity-70"
>
  <p>
    Seats were sold through a product page on a partner's online shop, with no date and no seat limit, and some in
    cash or by bank transfer. BeanWise wanted to take the payment itself, know who is coming to each class, and still
    let people ask on WhatsApp first.
  </p>
</div>

<!-- roadmap -->
<div class="lg:hidden mt-[30dvi]">
  <IconBox><svelte:component this={route} /></IconBox>
</div>
<Body
  label="Ten days to build the course site in June. The booking system took two months, from scoping in August to the last change in October."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[10dvi]"
/>
<div class="lg:mt-[10dvi] col-span-4 lg:col-span-1">
  <div class="hidden lg:block">
    <IconBox><svelte:component this={route} /></IconBox>
  </div>
  <Title label="Roadmap" text_size="h2" sm_col_span="4" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" />
</div>
<Journey label="Brief" step="1" date="Apr 7" overide="lg:col-start-1" />
<Journey label="Course Site" step="2" date="Jun 14 - Jun 24" />
<Journey label="Booking Scoped and Designed" step="3" date="Aug 12 - Aug 19" />
<Journey label="Build, Seven Rounds" step="4" date="Sep 12 - Sep 25" />
<Journey label="Checkout and Ticket" step="5" date="Oct 6 - Oct 16" />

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
  label="A Print Book on a Screen"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[25dvi] lg:h-[12dvi]"
  overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]"
/>
<Body
  label="Orange & Teal's book set the voice: a hand-drawn display face, eight colours from paper to espresso, red dashed trails and a coffee bean in a graduation cap. On the site the hand type runs big, red is kept for the one thing to press, and the trails become paths through the page. I rigged their mascot from the SVG so it could move."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[12dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>

<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={font} /></IconBox>
</div>
<div class="{borderAll} col-span-4 lg:col-span-2 lg:col-start-1 bg-[#F1F1F1] flex items-center justify-center lg:h-[36dvi]">
  <img
    class="block w-full h-auto lg:w-auto lg:h-full"
    src="/beanwise/type.webp"
    alt="The home page's type: Courses in Bangalore in tracked caps, Become BeanWise in the hand-drawn face, a body line, and the red button"
    loading="lazy"
  />
</div>
<div class="col-span-4 lg:col-span-1 grid content-start">
  <Body
    label="Handshake for the voice, hand-drawn and chunky."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Display"
    height="h-auto lg:h-[9dvi]"
    align="content-center"
  />
  <Body
    label="Outfit in tracked caps for labels and buttons."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Labels"
    height="h-auto lg:h-[9dvi]"
    align="content-center"
  />
  <Body
    label="Urbanist to read: course details, prices, the ticket."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Body"
    height="h-auto lg:h-[9dvi]"
    align="content-center"
  />
  <Body
    label="Caveat for the odd handwritten aside, used sparingly."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Hand"
    height="h-auto lg:h-[9dvi]"
    align="content-center"
  />
</div>
<div class="{borderAll} col-span-4 lg:col-span-1 bg-[#E2D6CF] flex items-center justify-center lg:h-[36dvi]">
  <img
    class="block w-3/4 lg:w-[85%] h-auto"
    src="/beanwise/mascot.webp"
    alt="The BeanWise mascot: a coffee bean in a graduation cap, reading in a cup of coffee"
    loading="lazy"
  />
</div>

<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={color} /></IconBox>
</div>
<div class="col-span-4 grid grid-cols-2 lg:grid-cols-4">
  {#each palette as c}
    <div
      class="{borderAll} col-span-1 h-[25dvi] lg:h-[10dvi] p-[5dvi] lg:p-[2dvi] flex flex-col justify-between"
      style="background: {c.hex}; color: {c.ink}"
    >
      <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{c.name}</p>
      <p class="text-cap_sm lg:text-cap_lg font-bold">{c.hex}</p>
    </div>
  {/each}
</div>
<Body
  label="The buyer's side plays the brand at full volume. The office studio keeps the type and the red and drops the play, so a list of names and seats stays easy to read at the end of a long day."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  heading="true"
  headingText="Two volumes"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:col-start-1"
/>

<!-- they book -->
<div class="mt-[30dvi] lg:mt-[15dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={user} /></IconBox>
</div>
<Title
  label="They Book"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="Someone unsure answers five questions and gets the course that fits, with its next date and the seats left. Then an email, a four-digit code, who's coming, payment, and the ticket."
  sm_col_span="4"
  lg_col_span="3"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
/>
<Clip
  src="/beanwise/finder"
  alt="The course finder on a phone: five questions, then This one fits, Manual Brewing Bootcamp, and the checkout asking for an email"
  overide="col-span-2 lg:col-span-1 lg:col-start-1 aspect-[640/1168]"
/>
<Clip
  src="/beanwise/ticket"
  alt="The ticket on a phone: the class, date and time, two seats, the address and directions"
  overide="col-span-2 lg:col-span-1 aspect-[640/1168]"
/>
<Clip
  src="/beanwise/email"
  alt="The booking email: You're in, with the class, the time, the place and the ticket"
  bg="bg-white"
  overide="hidden lg:block lg:col-span-1 aspect-[640/1168]"
/>
<div class="col-span-4 lg:col-span-1 grid content-start">
  <Body
    label="People take a class once or twice a year and would forget a password, so there's no account: an emailed code signs them in. Four digits for visitors, at the client's ask."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="No accounts"
    height="h-auto"
  />
  <Body
    label="The ticket has the time, the address and the way to the lab. It's read, never scanned."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Read, not scanned"
    height="h-auto"
  />
  <Body
    label="A full class offers its next date, and anyone who loses the race for the last seat is refunded automatically."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Sold out"
    height="h-auto"
  />
</div>

<!-- the office -->
<div class="mt-[30dvi] lg:mt-[15dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={building} /></IconBox>
</div>
<Title
  label="The Office"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="The studio works the same on a phone and a laptop. A change on one shows on the other, and on the public site."
  sm_col_span="4"
  lg_col_span="3"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
/>
<Clip
  src="/beanwise/studio-desk"
  alt="The studio on a laptop: the classes list, seats going from 7 of 7 to 7 of 8, and three new January dates opened"
  overide="col-span-4 lg:col-span-3 lg:col-start-1 aspect-[16/10] lg:aspect-auto lg:h-[42dvi]"
/>
<Clip
  src="/beanwise/studio-phone"
  alt="The studio on the owner's phone: a sold-out alert, seats raised from 7 to 8, and a booking opened"
  overide="col-span-2 lg:col-span-1 aspect-[640/1168] lg:aspect-auto lg:h-[42dvi]"
/>
<Body
  label="Each class opens on its roll: names and seats, with nothing to tick. The client asked for this view by name."
  sm_col_span="2"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Who's coming"
  height="h-auto lg:min-h-[12dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="Add a class copies a row a week on. Open these 3 puts them on sale."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Open new dates"
  height="h-auto lg:min-h-[12dvi]"
/>
<Body
  label="The studio never moves money; it records what the office did. Refund on the payment dashboard, then Mark refunded. Seats sold elsewhere are added by hand, and it won't oversell."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Never touches money"
  height="h-auto lg:min-h-[12dvi]"
/>
<Body
  label="A bell, an email and a push when a class sells out or is down to two seats."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Alerts"
  height="h-auto lg:min-h-[12dvi]"
/>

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
  label="Payments confirm themselves three ways: the payment service's notice, the buyer's browser, and a check every ten minutes. Reminders go out the day before, and one switch sends every Book button back to the enquiry form. The build ran in seven rounds, each reviewed and tested before the next: 1,422 unit and 409 database tests, and a QA pass over 170+ flows that fixed 54 of 55 issues."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  height="h-auto lg:min-h-[15dvi]"
  overide="lg:col-start-1"
/>
<div
  class="{borderAll} col-span-4 lg:col-span-3 stack grid grid-cols-2 lg:grid-cols-4 content-center lg:text-h2_lg p-[5dvi] font-['ringold-sans'] lg:px-[2dvi] gap-x-[4dvi] gap-y-[2dvi] lg:gap-x-[1.5dvi] lg:gap-y-[0.5dvi] h-auto bg-white bg-opacity-70"
>
  {#each stack as s}<p>{s}</p>{/each}
</div>

<!-- where it stands -->
<div class="mt-[30dvi] lg:mt-[10dvi] flex justify-end w-fit lg:w-full">
  <IconBox><svelte:component this={learn} /></IconBox>
</div>
<Body
  label="The course site is live. The booking side is built and runs on a staging host with test payments; it opens once BeanWise has its live payment account and email set up."
  sm_col_span="4"
  lg_col_span="1"
  align="content-center"
  text_col="col-span-1"
  heading="true"
  headingText="Where it stands"
  height="h-auto lg:min-h-[10dvi]"
  overide="lg:mt-[10dvi]"
/>
<Body
  label="Open the first real dates, read every email in real Gmail and Outlook, and once seats sell, count how many people book without messaging first."
  sm_col_span="4"
  lg_col_span="2"
  align="content-center"
  text_col="col-span-1"
  heading="true"
  headingText="What I'd do next"
  height="h-auto lg:min-h-[10dvi]"
  overide="lg:mt-[10dvi]"
/>

<style>
  @media (max-width: 1023px) {
    .stack {
      font-size: 6.5dvi;
      line-height: 6.5dvi;
    }
  }
</style>
