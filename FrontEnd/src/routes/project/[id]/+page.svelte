<script lang="ts">
  import { onMount } from "svelte";
  import { goto } from "$app/navigation";
  import { page } from "$app/stores";

  let projectId: string = "";
  let requesterId: string = "";
  let initials: string = "";
  let project: any = null;
  let message: string = "";
  let loading = true;

  $: projectId = $page.params.id;
  $: requesterId = $page.url.searchParams.get("requester_id") || "";
  $: initials = $page.url.searchParams.get("initials") || "";

  console.log("🔍 URL Parameters");
  console.log("Project ID:", projectId);
  console.log("Requester ID:", requesterId);
  console.log("Initials:", initials);

  async function fetchProject() {
    try {
      console.log(`📡 Fetching project ${projectId} for requester ${requesterId}...`);
      const res = await fetch(`http://localhost:8000/project/${projectId}?requester_id=${requesterId}`);
      const data = await res.json();
      console.log("✅ Project response:", data);

      if (res.ok) {
        let rawList = data.project.IPList;
        console.log("📦 Raw IPList:", rawList);

        try {
          if (typeof rawList === "string") {
            rawList = JSON.parse(rawList);
            console.log("🔄 Parsed IPList:", rawList);
          }
        } catch (e) {
          console.warn("⚠️ Failed to parse IPList:", rawList);
        }

        data.project.IPList = Array.isArray(rawList) ? rawList : [];
        project = data.project;
      } else {
        console.error("❌ API returned error:", data.detail);
        message = data.detail || "Project not found.";
      }
    } catch (err) {
      console.error("❌ Failed to fetch project:", err);
      message = "❌ Failed to load project.";
    } finally {
      loading = false;
    }
  }

  async function toggleLock(lockState: boolean) {
    console.log(`🔒 Attempting to ${lockState ? "lock" : "unlock"} project...`);
    try {
      const res = await fetch(`http://localhost:8000/project/${projectId}/lock-toggle`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: parseInt(requesterId),
          initials,
          lock: lockState
        })
      });

      const data = await res.json();
      console.log("🔁 Lock toggle response:", data);

      if (res.ok) {
        message = `✅ ${data.message}`;
        project.isLocked = lockState;
      } else {
        console.error("❌ Lock API error:", data.detail);
        message = `❌ ${data.detail}`;
      }
    } catch (err) {
      console.error("❌ Lock toggle failed:", err);
      message = "❌ Failed to update lock state.";
    }
  }

  function goBack() {
    console.log("🔙 Navigating back to /project");
    goto("/project");
  }

  onMount(() => {
    console.log("🚀 Page mounted, fetching project...");
    fetchProject();
  });
</script>


<style>
  .project-container {
    padding: 2rem;
  }

  .project-info {
    background: #f5f5f5;
    padding: 1rem;
    border-radius: 0.5rem;
  }

  .lock-toggle {
    margin-top: 1rem;
  }
</style>

<div class="project-container">
  <h1>Project Dashboard</h1>
  <button on:click={goBack} style="margin-bottom: 1rem;">⬅️ Back to Projects</button>

  {#if loading}
    <p>Loading project data...</p>
  {:else if message}
    <p class="error">{message}</p>
  {:else if project}
    <div class="project-info">
      <h2>{project.name}</h2>
      <p><strong>Project ID:</strong> {project.id}</p>
      <p><strong>Owner:</strong> {project.owner}</p>
      <p><strong>Locked:</strong> {project.isLocked ? "Locked" : "Unlocked"}</p>
      <p><strong>Files:</strong> {project.files.length > 0 ? project.files.join(", ") : "No files"}</p>
      <p><strong>IP List:</strong></p>
      <ul>
        {#each project.IPList as [ip, port]}
          <li>{ip}:{port}</li>
        {/each}
      </ul>

      <div style="margin-top: 1rem;">
        <button on:click={() => goto(`/runTools?projectId=${projectId}&initials=${initials}`)}>
          Run Tools for This Project
        </button>
      </div>
      

      {#if project.owner === initials}
        <div class="lock-toggle">
          <button on:click={() => toggleLock(!project.isLocked)}>
            {project.isLocked ? "Unlock Project" : "Lock Project"}
          </button>
        </div>
      {/if}
    </div>
  {/if}
</div>
