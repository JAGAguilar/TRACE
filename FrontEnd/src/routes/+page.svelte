<script>
  import { goto } from '$app/navigation';
  import BackgroundLines from "$lib/components/BackgroundLines.svelte";
  import { slide } from 'svelte/transition';
  import { getApiBase, setServerMode } from '../config.js';
  import { onMount } from 'svelte';

  let startClicked = false;
  let serverMode = "ip"; // default mode
  let isIpMode = true;

  onMount(() => {
    const stored = localStorage.getItem("serverMode");
    if (stored) {
      serverMode = stored;
      isIpMode = serverMode === 'ip';
    }
  });

  function goToRoleSelector() {
    goto('./role-selector');
  }

  function toggleMode() {
    isIpMode = !isIpMode;
    serverMode = isIpMode ? 'ip' : 'local';
    setServerMode(serverMode);
    localStorage.setItem("serverMode", serverMode);
    console.log(`Server mode has been toggled to ${serverMode === 'ip' ? 'Server IP (10.1.0.10)' : 'Localhost (127.0.0.1)'}`);
  }
</script>

<style>
  /* ===== Overall Page Layout ===== */
  html, body {
    height: 100%;
    width: 100%;
    margin: 0;
    padding: 0;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background-color: #f0f1f1;
  }

  .page {
    position: relative;
    min-height: 100vh;
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }

  /* ===== Toggle Switch Styles ===== */
  .mode-toggle {
    position: absolute;
    top: 1rem;
    left: 1rem;
    display: flex;
    align-items: center;
    background: white;
    padding: 0.5rem 1rem;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    font-size: 0.9rem;
    gap: 0.5rem;
    z-index: 10;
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

  /* ===== Top Navigation ===== */
  .top-nav {
    position: absolute;
    top: 1rem;
    right: 1rem;
    display: flex;
    gap: 1rem;
    font-size: 0.9rem;
  }

  .top-nav a {
    text-decoration: none;
    color: #333;
    font-weight: 500;
  }

  .top-nav a:hover {
    text-decoration: underline;
  }

  /* ===== Hero Section ===== */
  .hero {
    flex: 1;
    position: relative;
    padding: 3rem 2rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
  }

  .hero h1 {
    font-size: 3rem;
    margin-bottom: 1rem;
    font-weight: bold;
  }

  .hero p {
    max-width: 600px;
    font-size: 1rem;
    color: #555;
    margin-bottom: 2rem;
    line-height: 1.5;
  }

  .start-btn {
    background-color: #4ea8b2;
    color: white;
    border: none;
    padding: 0.8rem 1.5rem;
    border-radius: 4px;
    cursor: pointer;
    font-size: 1rem;
  }

  .start-btn:hover {
    background-color: #3b8991;
  }
</style>

<div class="page">
  <BackgroundLines />

  <!-- Mode Toggle -->
  <div class="mode-toggle">
    <label>Mode:</label>
    <label class="switch">
      <input type="checkbox" bind:checked={isIpMode} on:change={toggleMode}>
      <span class="slider"></span>
    </label>
    <span>{isIpMode ? 'Server IP' : 'Localhost'}</span>
  </div>

  <!-- Top Navigation -->
  <nav class="top-nav">
    <a href="./">Dashboard</a>
    <a href="./">Settings</a>
  </nav>

  <!-- Hero Section -->
  <section class="hero" transition:slide={{ duration: 1500 }}>
    <h1>Elevate Your Security Strategy with TRACE</h1>
    <p>
      A Cybersecurity Platform to Protect Your Digital Assets. Detect Vulnerabilities,
      Strengthen Defense, and Secure Your Network Seamlessly. Gain Real-Time Insights
      and Proactive Protection.
    </p>
    <button class="start-btn" on:click={goToRoleSelector}>START</button>
  </section>
</div>
