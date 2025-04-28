<script lang="ts">
  import { onMount } from 'svelte';
  let progress = 0;
  let scanResults = [];

  async function fetchProgress() {
    const res = await fetch('http://localhost:8000/tools/sql-injection/progress');
    const data = await res.json();
    progress = data.progress;
  }

  async function fetchResults() {
    const res = await fetch('http://localhost:8000/tools/sql-injection/results');
    const data = await res.json();
    scanResults = data.results;
  }

  onMount(() => {
    const interval = setInterval(async () => {
      await fetchProgress();
      await fetchResults();
      if (progress >= 100) clearInterval(interval);
    }, 3000); // poll every 3 seconds
  });
</script>

<div class="flex flex-col p-8 gap-6">
  <h1 class="text-2xl font-bold">SQL Injection</h1>

  <div class="w-full bg-gray-200 rounded-full h-3">
    <div class="bg-blue-500 h-3 rounded-full" style="width: {progress}%"></div>
  </div>
  <p class="text-gray-600">{progress}% Scanning...</p>

  <div class="grid grid-cols-4 gap-4 text-center">
    <div>
      <p class="font-bold">Testing Type</p>
      <p>114840</p> <!-- Static as per your example -->
    </div>
    <div>
      <p class="font-bold">Processed Requests</p>
      <p>{scanResults.length}</p>
    </div>
    <div>
      <p class="font-bold">Effective Payloads</p>
      <p>{scanResults.filter(r => r.vulnerable).length}</p>
    </div>
    <div>
      <p class="font-bold">Response Time</p>
      <p>~0.5s</p> <!-- Approximate or hardcoded for now -->
    </div>
  </div>

  <table class="w-full mt-6 border">
    <thead>
      <tr class="bg-gray-100">
        <th>#</th>
        <th>Parameter</th>
        <th>Method</th>
        <th>Type</th>
        <th>Payload</th>
        <th>Status</th>
        <th>Length</th>
        <th>Vulnerable</th>
      </tr>
    </thead>
    <tbody>
      {#each scanResults as result}
      <tr class="text-center border-t">
        <td>{result.id}</td>
        <td>{result.parameter}</td>
        <td>{result.method}</td>
        <td>{result.type}</td>
        <td>{result.payload}</td>
        <td>{result.status}</td>
        <td>{result.length}</td>
        <td>{result.vulnerable ? 'True' : 'False'}</td>
      </tr>
      {/each}
    </tbody>
  </table>
</div>
