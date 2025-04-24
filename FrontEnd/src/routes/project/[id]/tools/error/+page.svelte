<script>
    import { page } from '$app/state';

    let errorMessage = page.params.message|| 'An error occurred';
</script>

<h1>Error</h1>
<p>{errorMessage}</p>
<a href="/">Go back Home</a>


