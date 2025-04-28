<script lang="ts">
  let targetUrl = 'https://juice-shop.herokuapp.com';
  let port = '3306';
  let username = 'admin';
  let password = 'password';
  let enumerationLevel = 'Basic';
  let timeout = 30;
  let additionalParams = '';
  let databaseEnumeration = true;

  async function startScan() {
    try {
      const response = await fetch('http://localhost:8000/tools/sql-injection/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          targetUrl,
          port,
          username,
          password,
          enumerationLevel,
          timeout,
          additionalParams,
          databaseEnumeration
        })
      });

      if (response.ok) {
        alert('Scan started successfully!');
        window.location.href = '/project/1/tools/sql-injection/running'; // Replace '1' dynamically later
      } else {
        alert('Failed to start scan.');
      }
    } catch (error) {
      console.error('Error starting scan:', error);
      alert('An error occurred.');
    }
  }
</script>

<div class="flex flex-col gap-6 p-8">
  <h1 class="text-2xl font-bold">SQL Injection</h1>

  <div class="flex items-center gap-4">
    <label class="flex items-center gap-2">
      <input type="checkbox" bind:checked={databaseEnumeration} class="accent-blue-500" />
      Database Enumeration
    </label>
  </div>

  <div class="flex flex-col gap-4">
    <input type="text" placeholder="Target URL" bind:value={targetUrl} class="input" />
    <input type="text" placeholder="Port" bind:value={port} class="input" />
    <input type="text" placeholder="Database Username" bind:value={username} class="input" />
    <input type="password" placeholder="Database Password" bind:value={password} class="input" />
    <input type="text" placeholder="Enumeration Level" bind:value={enumerationLevel} class="input" />
    <input type="number" placeholder="Timeout (seconds)" bind:value={timeout} class="input" />
    <input type="text" placeholder="Additional Parameters" bind:value={additionalParams} class="input" />
  </div>

  <button on:click={startScan} class="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 w-32">
    Start
  </button>
</div>

<style>
  .input {
    border: 1px solid #ccc;
    padding: 0.5rem;
    border-radius: 0.375rem;
  }
</style>
