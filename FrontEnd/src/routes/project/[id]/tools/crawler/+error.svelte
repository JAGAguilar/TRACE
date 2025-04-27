<script>
    import { page } from '$app/state';
    const projectID = page.params.id;
</script>

{#if page.status === 404}
    <h1>Page not found</h1>
    <p>The page you’re looking for doesn’t exist.</p>
    <a href="/{projectID}/tools">Go back to tools dashboard</a>
{:else}
    <h1>{page.status}</h1>
    <p>{page.error?.message ?? 'Internal Error'}</p>
    <a href="/{projectID}/tools">Go back to tools dashboard</a>
{/if}
