<script lang="ts">
  import { goto } from '$app/navigation';
  import { currentUser } from '$lib/stores/user';
  import { API_BASE } from '../../config';

  type User = {
    id: number;
    name: string;
    role: string;
  };

  import {fade} from 'svelte/transition'
  let initials = '';
  let user: User | null = null;

  async function selectRole(role: string) {
    if (!initials.trim()) return;

    const response = await fetch(`http://${API_BASE}/user/identify`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        initials: initials.trim(),
        role
      })
    });

    const result = await response.json();

    if (response.ok) {
      user = result;
      currentUser.set(user);
      goto('/project');
    } else {
      alert("Failed to log in.");
    }
  }
</script>


<div class="selector-container">
  <h1>Select Your Role</h1>
  <div class="initials-input">
    <p>Enter your initials:</p>
    <input type="text" bind:value={initials} placeholder="e.g., K.C" />
  </div>

  <div class="role-buttons">
    <button on:click={() => selectRole('analyst')}>Analyst</button>
    <button on:click={() => selectRole('lead_analyst')}>Lead Analyst</button>
  </div>
</div>

<style>
  /* Basic Reset + Global Font */
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }

  html, body {
    height: 100%;
    width: 100%;
    background-color: #f0f1f1; /* Page background color */
  }

  .selector-container {
    text-align: center;
    margin-top: 5rem;
  }

  .selector-container h1 {
    margin-bottom: 2rem;
    font-size: 2rem;
    font-weight: bold;
  }

  .initials-input {
    margin-top: 2rem;
    margin-bottom: 2rem; /* Added padding between initials and buttons */
  }

  .initials-input p {
    margin-bottom: 0.5rem;
    font-size: 1rem;
  }

  .initials-input input {
    padding: 0.6rem;
    font-size: 1rem;
    border: 1px solid #ccc;
    border-radius: 4px;
    width: 200px;
  }

  .role-buttons {
    margin-bottom: 2rem;
  }

  button {
    margin: 0 1rem;
    padding: 0.6rem 1.2rem;
    background-color: #4ea8b2;
    color: #fff;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 1rem;
  }

  button:hover {
    background-color: #3b8991;
  }
</style>