<script>
    import {navState} from '$lib/store.js'
    import {onMount} from 'svelte';
    import Button from '$lib/components/Button.svelte';
    import User from '$lib/components/icons/user.svelte';
    import Play from '$lib/components/icons/play.svelte';
    import { goto } from '$app/navigation'
    import { page } from '$app/stores';
    import Briefcase from '$lib/components/icons/briefcase.svelte';
    const routes = { about: '/about', play: '/play', work: '/' };
    let onClick = (label)=>{
        navState.update(label)
        goto(routes[label] || '/',{noScroll:true})
    }
    // the tab follows the address, so Back and links from inside a page keep it right
    $: {
        const top = $page.url.pathname.split('/')[1];
        navState.update(top == 'about' ? 'about' : top == 'play' ? 'play' : 'work');
    }
</script>
<!-- one sticky row: three tabs fit a phone's two columns, smaller there and without icons -->
<div class="sticky top-[15dvi] lg:top-0 z-50 col-span-2 lg:col-span-3 grid grid-cols-3">
<Button label="about" compact={true} mode="{$navState=='about'?'active':'primary'}" {onClick} invert={false} logo={true} sticky={false}>
    <svelte:component this={User} {onClick}/>
</Button>
<Button label="work" compact={true} mode="{$navState=='work'?'active':'primary'}" {onClick} invert={false} logo={true} sticky={false}>
    <svelte:component this={Briefcase} {onClick}/>
</Button>
<Button label="play" compact={true} mode="{$navState=='play'?'active':'primary'}" {onClick} invert={false} logo={true} sticky={false}>
    <svelte:component this={Play} {onClick}/>
</Button>
</div>
