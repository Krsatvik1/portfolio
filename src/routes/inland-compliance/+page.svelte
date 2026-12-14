<script>
  import CaseStudy from "$lib/components/CaseStudy.svelte";
  import c from "$lib/cases/inland-compliance.json";
</script>

<svelte:head>
  <title>KUMAR SATVIK | Inland Compliance</title>
  <meta name="description" content={"Inland Compliance: a web app for Inland Power, a power group in Jharkhand. Each legal duty is set up once as steps, with a person and a date on each, and the department head approves the proof from a phone. Designed and built by Kumar Satvik."} />
  <meta property="og:title" content="Inland Compliance, by Kumar Satvik" />
  <meta property="og:description" content={"Legal duties app for a power group"} />
</svelte:head>

<CaseStudy {c} />
