<script lang="ts">
  let host = '127.0.0.1';
  let port = 3306;
  let username = '';
  let password = '';
  let projectId = '';
  let result: any = null;
  let loading = false;
  let error = '';

  async function runEnumeration() {
    loading = true;
    result = null;
    error = '';

    const formData = new FormData();
    formData.append('host', host);
    formData.append('port', port.toString());
    formData.append('username', username);
    formData.append('password', password);
    formData.append('project_id', projectId);

    try {
      const res = await fetch('/tools/db-enumerator/', {
        method: 'POST',
        body: formData
      });

      const data = await res.json();
      if (data.status === 'success') {
        result = data;
      } else {
        error = data.message || 'Failed to enumerate database.';
      }
    } catch (err) {
      error = 'Failed to connect to backend.';
    } finally {
      loading = false;
    }
  }
</script>

<style>
  form {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    max-width: 500px;
  }
  input, button {
    padding: 0.5rem;
    font-size: 1rem;
  }
</style>

<h2>Database Enumeration Tool</h2>

<form on:submit|preventDefault={runEnumeration}>
  <input bind:value={host} placeholder="Host (e.g. 127.0.0.1)" required />
  <input type="number" bind:value={port} placeholder="Port (e.g. 3306)" required />
  <input bind:value={username} placeholder="Username" required />
  <input type="password" bind:value={password} placeholder="Password" required />
  <input bind:value={projectId} placeholder="Project ID" required />
  <button type="submit" disabled={loading}>
    {loading ? 'Enumerating...' : 'Run Enumeration'}
  </button>
</form>

{#if error}
  <p style="color: red;">{error}</p>
{/if}

{#if result}
  <h3>Enumeration Result:</h3>
  <pre>{JSON.stringify(result, null, 2)}</pre>
{/if}
