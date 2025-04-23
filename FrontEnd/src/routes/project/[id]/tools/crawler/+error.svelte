<script>
    import { page } from '$app/state';
</script>

{#if page.status === 404}
    <h1>Page not found</h1>
    <p>The page you’re looking for doesn’t exist.</p>
    <a href="/">Go back home</a>
{:else}
    <h1>{page.status}</h1>
    <p>{page.error?.message ?? 'Internal Error'}</p>
    <a href="/">Go back home</a>
{/if}
