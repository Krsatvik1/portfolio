<script>
  import { lazyVideo } from "$lib/lazyVideo.js";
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
  // the three faces, each shown set in itself (rendered from the brand's own fonts)
  const faces = [
    { id: "display", pw: 708, ph: 88, role: "Headings", face: "Handshake", sample: "Become BeanWise", w: "100%", note: "Handshake, a hand-drawn typeface, for the big headings." },
    { id: "label", pw: 774, ph: 39, role: "Labels", face: "Outfit", sample: "See our new courses", w: "100%", note: "Outfit in spaced capitals for labels and buttons." },
    { id: "body", pw: 746, ph: 61, role: "Body", face: "Urbanist", sample: "Small groups, real machines.", w: "92%", note: "Urbanist for reading: course details, prices and the ticket." },
  ];
  const stack = ["Next.js", "React", "Postgres", "Razorpay", "AWS SES", "Web Push", "GSAP", "Framer Motion"];
</script>

<svelte:head>
  <title>KUMAR SATVIK | BeanWise</title>
  <meta
    name="description"
    content="BeanWise: a course site and a booking system for a coffee school in Bengaluru. The booking system lets people pick a date, pay for a seat and get a ticket. Researched, designed and built by Kumar Satvik."
  />
  <meta property="og:title" content="BeanWise, by Kumar Satvik" />
  <meta
    property="og:description"
    content="A course site and a booking system for BeanWise, a coffee school in Bengaluru. The booking system lets people pick a date and pay for a seat, and shows the office who is coming."
  />
</svelte:head>

<div class="col-span-4"></div>

<!-- header -->
<div class="lg:col-span-4 col-span-4 grid grid-cols-2 lg:grid-cols-4 bg-white bg-opacity-70">
  <div class="{borderAll} lg:col-span-4 col-span-2 grid grid-cols-2 lg:grid-cols-4 lg:h-[35dvi]">
    <div
      class="flex-col p-[5dvi] py-[10dvi] lg:p-[2dvi] justify-center gap-[4dvi] lg:gap-[1.5dvi] flex col-span-2 lg:col-span-3"
    >
      <div class="text-cap_sm lg:text-cap_lg font-bold uppercase">Website / Booking / Office App</div>
      <div class="text-h1_sm lg:text-h1_lg font-['ringold-sans']">BeanWise: A Coffee School Ready to Sell Its Own Seats</div>
      <p class="text-base_sm lg:text-base_lg lg:max-w-[34dvi]">
        BeanWise teaches barista, brewing and tasting classes in its own lab in Bengaluru. Another studio, Orange & Teal,
        made their brand. I designed and built their course site, and a booking system where people pick a date, pay for
        a seat and get a ticket. The office sees who is coming in its own app.
      </p>
    </div>
    <div class="h-full flex flex-col justify-end col-span-2 lg:col-span-1 -ml-[1px] lg:ml-0">
      <Title label="Role" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[15dvi] lg:h-[5dvi]" marginT={true} />
      <Body label="Research, design and build" sm_col_span="2" lg_col_span="1" text_col="col-span-1" height="h-[15dvi] lg:h-[5dvi]" />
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
  alt="The courses page on a laptop: the red course finder card, then each course with its next date and the seats left"
  overide="col-span-4 lg:col-span-3 aspect-[16/10] lg:aspect-auto lg:h-[42dvi] mt-[15dvi] lg:mt-[5dvi]"
/>
<!-- on a phone the two phone recordings share a row; from lg they join the page grid -->
<div class="col-span-4 grid grid-cols-2 lg:contents">
  <Clip
    src="/beanwise/home"
    alt="The home page on a phone: Become BeanWise, the red See our new courses button, and the mascot"
    overide="col-span-1 aspect-[640/1168] lg:aspect-auto lg:h-[42dvi] lg:mt-[5dvi]"
  />
  <Clip
    src="/beanwise/course"
    alt="A course page on a phone: Manual Brewing Bootcamp, its length and class size, then its next date with 2 seats left and Book a seat"
    overide="col-span-1 aspect-[640/1168] lg:hidden"
  />
</div>
<Body
  label="The site on a laptop and a phone. Courses on sale show their next date and the seats still open."
  sm_col_span="4"
  lg_col_span="4"
  text_col="col-span-1"
  height="h-auto lg:h-[5dvi]"
  align="content-center"
  overide="lg:col-start-1"
/>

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
  overide="lg:mt-[5dvi] lg:col-start-1"
/>
<div class="lg:mt-[5dvi] lg:flex hidden">
  <IconBox><svelte:component this={research} /></IconBox>
  <IconBox><svelte:component this={brush} /></IconBox>
  <IconBox><svelte:component this={code} /></IconBox>
</div>
<Body
  overide="lg:col-start-1"
  label="Wrote down how five kinds of people choose a coffee class, from home brewers to companies booking for a team, then planned the booking system with BeanWise."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Researcher"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Designed the course site from Orange & Teal's brand book, then the course finder, the checkout, the ticket and BeanWise Studio, the office's own app."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Designer"
  height="h-auto lg:min-h-[10dvi]"
/>
<Body
  label="Built the course site and put it live. Then I built the booking system and BeanWise Studio, with payments, sign-in with a code sent by email, reminders and alerts."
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
    People bought seats on a partner's online shop, with no date picked and no limit on how many could buy. Others paid
    in cash or by bank transfer. BeanWise wanted to take the payment on its own site, know who is coming to each class,
    and still let people ask on WhatsApp first.
  </p>
</div>

<!-- roadmap -->
<div class="lg:hidden mt-[30dvi]">
  <IconBox><svelte:component this={route} /></IconBox>
</div>
<Body
  label="The course site took ten days in June. The booking system took two months, from planning in August to the last change in October."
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
<Journey label="Booking Planned and Designed" step="3" date="Aug 12 - Aug 19" />
<Journey label="Booking and Studio Built" step="4" date="Sep 12 - Sep 25" />
<Journey label="New Checkout and Ticket" step="5" date="Oct 6 - Oct 16" />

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
  label="The Brand on the Site"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[25dvi] lg:h-[12dvi]"
  overide="lg:col-start-1 mt-[15dvi] lg:mt-[5dvi]"
/>
<Body
  label="Orange & Teal's brand book has a hand-drawn typeface, eight colours, red dashed lines and a mascot: a coffee bean in a graduation cap. On the site the hand-drawn type is used for the big headings, red goes on buttons like See our new courses and My Ticket, and the dashed lines run through the home page. I animated the mascot: it sits in a cup of coffee and turns a page of its book."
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
<div class="{borderAll} col-span-4 lg:col-span-2 lg:col-start-1 bg-[#F1F1F1] flex items-center justify-center p-[5dvi] lg:p-[2dvi] lg:h-[36dvi]">
  <img
    class="block w-full h-auto lg:w-auto lg:h-full"
    src="/beanwise/type.webp"
    width="700"
    height="800"
    alt="The home page's type: Courses in Bangalore in spaced capitals, Become BeanWise in the hand-drawn face, a body line, and the red button"
    loading="lazy"
  />
</div>
<div class="col-span-4 lg:col-span-1 flex flex-col">
  {#each faces as f}
    <div class="{borderAll} bg-white bg-opacity-70 h-auto lg:flex-1 p-[5dvi] lg:p-[2dvi] flex flex-col justify-center gap-[3dvi] lg:gap-[0.9dvi]">
      <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{f.role}</p>
      <img class="block h-auto max-w-full" style="width:{f.w}" width={f.pw} height={f.ph} src="/beanwise/type-{f.id}.webp" alt="{f.face}: {f.sample}" loading="lazy" />
      <p class="text-base_sm lg:text-base_lg">{f.note}</p>
    </div>
  {/each}
</div>
<div class="{borderAll} col-span-4 lg:col-span-1 bg-[#E2D6CF] flex items-center justify-center py-[5dvi] lg:py-0 lg:h-[36dvi]">
  <!-- the loop the live home page plays, set on this cell's cream -->
  <video
    class="block w-3/4 lg:w-[85%] aspect-[504/480] h-auto"
    muted
    loop
    playsinline
    preload="none"
    poster="/beanwise/mascot.webp"
    data-src="/beanwise/mascot.mp4"
    aria-label="The BeanWise mascot, a coffee bean in a graduation cap, turning a page of its book in a cup of coffee"
    use:lazyVideo
  ></video>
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
  label="BeanWise Studio keeps the hand-drawn headings and the red on plain white, with no mascot or dashed lines, so long lists of names stay easy to read."
  sm_col_span="4"
  lg_col_span="2"
  text_col="col-span-1"
  heading="true"
  headingText="A plainer app for the office"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:col-start-1"
/>

<!-- they book -->
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={user} /></IconBox>
</div>
<Title
  label="From Course Finder to Ticket"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="Someone who isn't sure answers five questions and sees the course that fits. Then they get a code by email, add who's coming, pay, and get their ticket."
  sm_col_span="4"
  lg_col_span="3"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
/>
<div class="col-span-4 grid grid-cols-2 lg:contents">
  <Clip
    src="/beanwise/finder"
    alt="The course finder on a phone: five questions, then This one fits, Manual Brewing Bootcamp, and the checkout asking for an email"
    overide="col-span-1 lg:col-start-1 aspect-[640/1168]"
  />
  <Clip
    src="/beanwise/ticket"
    alt="The ticket on a phone, opened from the bar at the top: Manual Brewing Bootcamp on Sun 27 Dec, 2:00 to 5:30 PM, two seats, Vasanth Nagar, Get directions, Share, Details and Can't make it"
    overide="col-span-1 aspect-[640/1168]"
  />
  <Clip
    src="/beanwise/email"
    alt="The reminder email the day before, Your class is tomorrow: the class, time, place, names, how to get there and Open my ticket"
    bg="bg-white"
    overide="hidden lg:block lg:col-span-1 aspect-[640/1168]"
  />
</div>
<div class="col-span-4 lg:col-span-1 flex flex-col">
  <Body
    label="People book a class about twice a year and would forget a password, so there is no account. A four-digit code sent to their email signs them in."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Sign in with a code"
    height="h-auto"
  />
  <Body
    label="The ticket opens from the bar at the top of the site. It shows the class, the date and time, who is coming and the way to the lab."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="The ticket"
    height="h-auto"
  />
  <Body
    label="The course finder asks how many are coming and only shows dates with enough seats for everyone."
    sm_col_span="4"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Dates with enough seats"
    height="h-auto lg:flex-1"
  />
</div>

<!-- the office -->
<div class="mt-[15dvi] lg:mt-[5dvi] flex col-start-1 w-fit lg:w-full">
  <IconBox><svelte:component this={building} /></IconBox>
</div>
<Title
  label="Sold-Out Alerts and New Dates"
  text_size="h2"
  sm_col_span="4"
  lg_col_span="1"
  height="h-[20dvi] lg:h-[10dvi]"
  overide="lg:col-start-1"
/>
<Body
  label="The office uses BeanWise Studio on a phone and a laptop. A seat added on the phone shows on the laptop, and dates opened on the laptop go on sale."
  sm_col_span="4"
  lg_col_span="3"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
/>
<Clip
  src="/beanwise/studio-desk"
  alt="BeanWise Studio on a laptop: the classes list, who is coming on 27 Dec, and three January dates opened at once"
  overide="col-span-4 lg:col-span-3 lg:col-start-1 aspect-[16/10] lg:aspect-auto lg:h-[42dvi]"
/>
<div class="col-span-4 grid grid-cols-2 lg:contents">
  <Clip
    src="/beanwise/studio-phone"
    alt="BeanWise Studio on a phone: a sold-out alert, seats raised from 7 to 8, who is coming, one booking's details, and the new January dates"
    overide="col-span-1 aspect-[640/1168] lg:aspect-auto lg:h-[42dvi]"
  />
  <Body
    label="Open a class to see every name and how many seats each booking has."
    sm_col_span="1"
    lg_col_span="1"
    text_col="col-span-1"
    heading="true"
    headingText="Who's coming"
    height="h-auto lg:min-h-[12dvi]"
    overide="lg:col-start-1"
  />
</div>
<Body
  label="Type the first date, then tap Add a class for each week after it. One more tap puts them all on sale."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Open new dates"
  height="h-auto lg:min-h-[12dvi]"
/>
<Body
  label="Seats sold elsewhere, in cash or on the partner's shop, are added by hand, so the site never sells more seats than a class has."
  sm_col_span="4"
  lg_col_span="1"
  text_col="col-span-1"
  heading="true"
  headingText="Seats sold elsewhere"
  height="h-auto lg:min-h-[12dvi]"
/>
<Body
  label="When a class sells out or is down to two seats, the office gets an alert in the app, by email and as a notification."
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
  label="The site hears about each payment from Razorpay and from the buyer's browser, and checks every ten minutes for any it missed."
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



<style>
  @media (max-width: 1023px) {
    .stack {
      font-size: 6.5dvi;
      line-height: 6.5dvi;
    }
  }
</style>
