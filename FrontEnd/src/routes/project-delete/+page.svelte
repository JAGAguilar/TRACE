<script lang="ts">
  import { onMount } from "svelte";
  import { currentUser } from "$lib/stores/user";
  import { get } from "svelte/store";
  import { goto } from "$app/navigation";
  import { getApiBase } from "../../config";

  //const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

  let projects: any[] = [];
  let message = "";

  // a map from projectId → array of members
  let membersByProject: Record<string, { id: string; name: string }[]> = {};

  // load all projects
  async function loadProjects() {
    try {
      const res = await fetch(`${getApiBase()}/project`);
      projects = await res.json();
      // once we have projects, fetch their members
      await Promise.all(projects.map(p => loadMembers(p.id)));
    } catch (err) {
      console.error(err);
      message = "❌ Failed to fetch projects.";
    }
  }

  // fetch members for one project
  async function loadMembers(projectId: string) {
    try {
      const res = await fetch(`${getApiBase()}/project/${projectId}/members`);
      membersByProject[projectId] = res.ok ? await res.json() : [];
    } catch (err) {
      console.error(`couldn't load members for ${projectId}`, err);
      membersByProject[projectId] = [];
    }
  }

  // call your add_member endpoint
  async function addMember(projectId: string, initials: string) {
  if (!initials) return;

  // grab the caller’s initials from your user store
  const caller = get(currentUser).name;

  // build the URL with both required query params
  const url = `${getApiBase()}/project/${projectId}/add_member`
    + `?user_initials=${encodeURIComponent(initials)}`
    + `&caller_initials=${encodeURIComponent(caller)}`;

  const res = await fetch(url, { method: "POST" });

  // inspect the full error payload
  const payload = await res.json().catch(() => ({}));
  if (res.ok) {
    await loadMembers(projectId);
    message = `✅ Added ${initials} to ${projectId}`;
  } else {
    console.error("AddMember failed:", payload);
    // stringify to avoid “[object Object]”
    message = `❌ ${typeof payload.detail === "string"
      ? payload.detail
      : JSON.stringify(payload)}`;
  }
}

  // call your remove_member endpoint
  async function removeMember(projectId: string, initials: string) {
    const res = await fetch(
      `${getApiBase()}/project/${projectId}/remove_member?user_initials=${encodeURIComponent(initials)}`,
      { method: "DELETE" }
    );
    if (res.ok) {
      await loadMembers(projectId);
      message = ` Removed ${initials} from ${projectId}`;
    } else {
      const err = await res.json().catch(() => ({}));
      message = `❌ ${err.detail || res.statusText}`;
    }
  }

  function goBack() {
    goto("/project");
  }

  onMount(loadProjects);
</script>

<style>
  .project-list { padding: 2rem; }
  .project-card {
    margin-bottom: 1.5rem;
    padding: 1rem;
    background: #f9f9f9;
    border-radius: 6px;
  }
  .members { margin-top: 0.5rem; }
  .members li { display: flex; align-items: center; }
  .members button { margin-left: 0.5rem; }
  .add-member { margin-top: 0.5rem; }
</style>

<div class="project-list">
  <h1>Manage / Delete Projects</h1>
  <button on:click={goBack}>Back to Projects</button>

  {#if message}
    <div class="message">{message}</div>
  {/if}

  {#each projects as project}
    <div class="project-card">
      <h2>{project.name} <small>({project.id})</small></h2>
      <p>Owner: {project.owner}</p>

      <!-- list current analysts on this project -->
      <ul class="members">
        {#each membersByProject[project.id] ?? [] as m}
          <li>
            {m.name}
            {#if $currentUser.name === project.owner}
              <button class="remove-btn"
              on:click={() => removeMember(project.id, m.name)}>Remove</button>
            {/if}
          </li>
        {/each}
        {#if (membersByProject[project.id] ?? []).length === 0}
          <li><em>No analysts assigned.</em></li>
        {/if}
      </ul>

      <!-- Only the owner sees this -->
      {#if $currentUser.name === project.owner}
        <div class="add-member">
          <input
            placeholder="Analyst Initials"
            bind:this={project[`input_${project.id}`] as HTMLInputElement}
          />
          <button
            on:click={() =>
              addMember(
                project.id,
                (project[`input_${project.id}`] as HTMLInputElement).value
              )
            }
          >
            Add Analyst
          </button>
        </div>
      {/if}

      <!-- delete project button -->
      <button
        style="background-color: #dc2626; color: #fff; margin-top: 1rem;"
        on:click={() => {
          if (
            confirm(`Delete project "${project.name}" permanently?`)
          ) {
            fetch(`${getApiBase()}/project-manager/${project.id}/delete?initials=${encodeURIComponent(get(currentUser).name)}`, {
              method: "DELETE"
            })
              .then(r => r.json())
              .then(d => {
                if (d.message) {
                  message = `✅ ${d.message}`;
                  projects = projects.filter(p => p.id !== project.id);
                } else {
                  message = `❌ ${d.detail || "Failed to delete"}`;
                }
              });
          }
        }}
      >
        Delete Project
      </button>
    </div>
  {/each}
</div>
