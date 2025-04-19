<script>
    export let error;
    export let status;
</script>

{#if status === 404}
    <h1>Page not found</h1>
    <p>The page you’re looking for doesn’t exist.</p>
    <a href="/">Go back home</a>
{:else}
    <h1>{status}</h1>
    <p>{error?.message ?? 'Page not found'}</p>
{/if}
