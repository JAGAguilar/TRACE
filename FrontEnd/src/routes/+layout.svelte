<script>
    let { children } = $props();
</script>

<main>
{@render children?.()}
</main>

<style>
    :root  {
        font-family: 'Poppins', sans-serif;
    }
    main{
        margin-top: 0;
        background: #f1f1f1;
        height: 100vh;
        padding-top: 1px;
        box-sizing: border-box;
    }
    :global(body){
        margin: 0;
    }
</style>
