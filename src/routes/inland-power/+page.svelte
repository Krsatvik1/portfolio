<script>
  import CaseStudy from "$lib/components/CaseStudy.svelte";
  import c from "$lib/cases/inland-power.json";
</script>

<svelte:head>
  <title>KUMAR SATVIK | Inland Power</title>
  <meta name="description" content={"Inland Power: an English and Hindi website for a power group in Jharkhand, with its clearances open to download. Designed and built by Kumar Satvik."} />
  <meta property="og:title" content="Inland Power, by Kumar Satvik" />
  <meta property="og:description" content={"Power company site with its clearances in English and Hindi"} />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;600&display=swap" />
</svelte:head>

<CaseStudy {c} />
