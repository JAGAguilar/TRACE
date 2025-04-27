<script>
  import { getApiBase, setServerMode } from '../config.js';
  import { onMount } from 'svelte';

  let serverMode = "ip"; // default
  let isIpMode = true; // 🛠️ New boolean variable for toggle

  onMount(() => {
    const stored = localStorage.getItem("serverMode");
    if (stored) {
      serverMode = stored;
      isIpMode = serverMode === 'ip';
    }
  });

  function toggleMode() {
    isIpMode = !isIpMode;
    serverMode = isIpMode ? 'ip' : 'local';
    // @ts-ignore
    setServerMode(serverMode);
    localStorage.setItem("serverMode", serverMode);
  }
</script>

<style>
  /* same style as before */
  .toggle-container {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 1rem;
  }
  .switch {
    position: relative;
    display: inline-block;
    width: 50px;
    height: 26px;
  }
  .switch input {
    opacity: 0;
    width: 0;
    height: 0;
  }
  .slider {
    position: absolute;
    cursor: pointer;
    top: 0; left: 0;
    right: 0; bottom: 0;
    background-color: #ccc;
    transition: 0.4s;
    border-radius: 34px;
  }
  .slider:before {
    position: absolute;
    content: "";
    height: 20px; width: 20px;
    left: 3px; bottom: 3px;
    background-color: white;
    transition: 0.4s;
    border-radius: 50%;
  }
  input:checked + .slider {
    background-color: #4ea8b2;
  }
  input:checked + .slider:before {
    transform: translateX(24px);
  }
</style>

<div class="toggle-container">
  <label>Mode:</label>
  <label class="switch">
    <input type="checkbox" bind:checked={isIpMode} on:change={toggleMode}>
    <span class="slider"></span>
  </label>
  <span>{isIpMode ? 'Server IP' : 'Localhost'}</span>
</div>
