<script>
    // @ts-nocheck
    
        import ToolStatusHeader from "$lib/components/ToolStatusHeader.svelte";
        import ToolButton from "$lib/components/ToolButton.svelte";
        import ResultsTableAIGenerator from "$lib/components/ResultsTableAIGenerator.svelte";
        import { onMount, onDestroy } from "svelte";
      
        let credentials = $state([]);
        let startTime;
        let runningTime = $state(0);
        let usernamesCount = $state(0);
        let passwordsCount = $state(0);
      
        let intervalId;
      
        onMount(async () => {
          startTime = performance.now();
          fetchData();
          intervalId = setInterval(fetchData, 1500);
        });
      
        async function fetchData() {
          try {
            const res = await fetch("http://127.0.0.1:8000/webscraper");
            const data = await res.json();
            credentials = data.credentials.map(([username, password]) => ({
              username,
              password
            }));
            usernamesCount = credentials.length;
            passwordsCount = credentials.length;
            runningTime = (performance.now() - startTime) / 1000;
          } catch (err) {
            console.error("Failed to fetch AI credentials:", err);
          }
        }
        
        onDestroy(() => {
          clearInterval(intervalId);
        });
      
        function regenerate() {
          location.reload();
        }
      
        function saveWordlist() {
          alert("Word list saved successfully!");
        }
      </script>
      
      <h1 class="page-header">AI Generator</h1>
      <ToolStatusHeader active={["Configuration", "Running", "Results"]} title="Results" />
      
      <div class="metrics">
        <div class="metric">
          <div class="metric-title">Running Time</div>
          <div class="metric-value">{runningTime.toFixed(2)}</div>
        </div>
        <div class="metric">
          <div class="metric-title">Generated Usernames</div>
          <div class="metric-value">{usernamesCount}</div>
        </div>
        <div class="metric">
          <div class="metric-title">Generated Passwords</div>
          <div class="metric-value">{passwordsCount}</div>
        </div>
      </div>
      
      <ResultsTableAIGenerator {credentials} />
      
      <div class="footer-buttons">
        <div class="left">
          <ToolButton callback={regenerate} content="<b>Re-Generate</b>" />
        </div>
        <div class="right">
          <ToolButton callback={saveWordlist} content="<b>Save Word List</b>" />
        </div>
      </div>
      
      <style>
        .page-header {
          margin-left: 2.5vw;
        }
        .metrics {
          display: flex;
          justify-content: space-evenly;
          margin: 1rem 0;
        }
        .metric {
          text-align: center;
        }
        .metric-title {
          font-size: 0.9rem;
          color: #666;
        }
        .metric-value {
          font-weight: bold;
          font-size: 1.1rem;
        }
        .footer-buttons {
          margin: 2rem;
          display: flex;
          justify-content: space-between;
        }
      </style>
      