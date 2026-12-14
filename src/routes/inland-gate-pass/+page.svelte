<script>
  import CaseStudy from "$lib/components/CaseStudy.svelte";
  import c from "$lib/cases/inland-gate-pass.json";
</script>

<svelte:head>
  <title>KUMAR SATVIK | Inland Gate Pass</title>
  <meta name="description" content={"Inland Gate Pass: visitors to Inland Power's plant in Jharkhand ask for a gate pass on their phone, a department head or HR approves it, and the guard scans them in. Designed by Kumar Satvik."} />
  <meta property="og:title" content="Inland Gate Pass, by Kumar Satvik" />
  <meta property="og:description" content={"Gate passes for a power plant"} />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&display=swap" />
</svelte:head>

<CaseStudy {c} />
