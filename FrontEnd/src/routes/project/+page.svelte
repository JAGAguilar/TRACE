<script lang="ts">
  import { onMount } from "svelte";
  import "$lib/styles/trace.css";
  import { goto } from "$app/navigation";
  import { currentUser } from "$lib/stores/user";
  import { get } from "svelte/store";

  let user = get(currentUser);

  let message: string = "";
  let projects: { id: string; name: string; owner: string; isLocked: boolean; files: string[] }[] = [];
  let showDialog = false;

  // Project Manager fields
  let newProjectId = "";
  let newProjectName = "";
  let startDate = "";
  let startTime = "";
  let leadAnalyst = "";
  let projectDescription = "";
  let uploadedFiles: File[] = [];

  function handleFileUpload(event: Event) {
    const input = event.target as HTMLInputElement;
    if (input.files) {
      uploadedFiles = Array.from(input.files);
    }
  }

  function removeFile(index: number) {
    uploadedFiles.splice(index, 1);
  }

  async function createProject() {
    if (!newProjectName || !startDate || !startTime || !leadAnalyst) {
      message = "❌ Please fill all required fields.";
      return;
    }

    try {
      const projectPayload = {
        name: newProjectName,
        owner: leadAnalyst,
        dateRange: [startDate, startDate],
        files: uploadedFiles.map((file) => file.name),
        description: projectDescription,
        IPList: [],
        isLocked: false,
        id: newProjectId || Math.random().toString(36).substring(2, 8)
      };

      const res = await fetch("http://localhost:8000/project/create", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(projectPayload)
      });

      const data = await res.json();
      if (res.ok) {
        message = `✅ ${data.message}`;
        showDialog = false;
        projects.push(projectPayload);
        // Reset fields
        newProjectId = "";
        newProjectName = "";
        leadAnalyst = "";
        projectDescription = "";
        startDate = "";
        startTime = "";
        uploadedFiles = [];
      } else {
        message = ` ${data.detail || "Could not create project"}`;
      }
    } catch (err) {
      message = " Failed to connect to server.";
    }
  }

  async function loadProjects() {
    try {
      const response = await fetch("http://localhost:8000/project");
      const data = await response.json();
      if (Array.isArray(data)) {
        projects = data;
      }
    } catch (err) {
      console.error("Error loading projects:", err);
    }
  }

  async function openProject(projectId: string) {
    if (!user?.id) {
      message = "❌ Please log in first.";
      return;
    }
    goto(`/project/${projectId}?requester_id=${user.id}`);
  }

  onMount(() => {
    loadProjects();
  });
</script>


<div>
  {#if user}
    <p class="message">👤 Logged in as <strong>{user.name}</strong> (Role: {user.role})</p>
  {:else}
    <p class="message">❌ No user found. <a href="/role-selector">Select your role</a></p>
  {/if}


  <div class="header-bar">
    <h1>TRACE System</h1>
    <div class="nav-buttons">
      <a href="/dbEnumerator"><button>Database Enumerator</button></a>
      <a href="/sql-injection"><button>SQL Injection</button></a><br><br>

      <button on:click={() => goto('/tools/tools-dashboard')}>Tools Dashboard</button>


      <button on:click={() => showDialog = true}>+ Create Project</button>
      
      <button on:click={() => {
        const dataStr = JSON.stringify(projects, null, 2);
        const blob = new Blob([dataStr], { type: "application/json" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = "projects.json";
        a.click();
        URL.revokeObjectURL(url);
      }}>Download JSON</button>

      <label class="file-upload-label">
        Choose JSON File
        <input type="file" accept="application/json" on:change={(e) => {
          const input = e.target as HTMLInputElement;
          const file = input.files?.[0];
          if (!file) return;
          const reader = new FileReader();
          reader.onload = (e) => {
            try {
              const importedData = JSON.parse(e.target?.result as string);

              const isValid = (typeof importedData.name === "string" &&
                              typeof importedData.id === "string" &&
                              typeof importedData.owner === "string" &&
                              typeof importedData.isLocked === "boolean" &&
                              Array.isArray(importedData.files) &&
                              importedData.IPList.every((ip: string | any[]) => Array.isArray(ip) && ip.length === 2 && 
                              typeof ip[0] === "string" && typeof ip[1] === "number")
              )

              if (isValid) {
                projects = importedData;
                message = "Projects imported successfully!";
              } else {
                message = "Invalid file format.";
              }
            } catch {
              message = "Failed to parse JSON.";
            }
          };
          reader.readAsText(file);
        }} />
      </label>
    </div>
  </div>

  {#if message}<div class="message">{message}</div>{/if}

  <div class="all-projects">
    <h2>Projects</h2>
    <table>
      <thead>
        <tr>
          <th>Project Name</th>
          <th>Project ID</th>
          <th>Lead Analyst</th>
          <th>Locked Status</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        {#if projects.length === 0}
          <tr>
            <td>N/A</td>
            <td>N/A</td>
            <!-- <td>{project.lastEdit}</td> -->
            <td>N/A</td>
            <td>N/A</td>
          </tr>
        {:else}
          {#each projects as project}
          <tr>
            <td>{project.name}</td>
            <td>{project.id}</td>
            <td>{project.owner}</td>
            <td>{project.isLocked ? "Locked" : "Unlocked"}</td>
            <td>
              <button on:click={() => openProject(project.id)}>Open</button>
            </td>
          </tr>          
        {/each}

        <a href="/project-delete">
          <button style="background-color: #dc2626; color: white; margin-top: 1rem;">
            Manage/Delete Projects
          </button>
        </a>
      
        {/if}
      </tbody>
    </table>
  </div>

  <!-- Modal UI -->
{#if showDialog}
<div class="modal">
  <div class="modal-content">
    <div style="display: flex; justify-content: space-between; align-items: center;">
      <h3>Create Project</h3>
      <button on:click={() => showDialog = false} style="font-size: 1.2rem;">✖</button>
    </div>

    <div class="form-container">
      <label>
        Project Name (required):
        <input type="text" bind:value={newProjectName} placeholder="Project Name" required />
      </label>

      <label>
        Start Date (required):
        <input type="date" bind:value={startDate} required />
      </label>

      <label>
        Start Time (required):
        <input type="time" bind:value={startTime} required />
      </label>

      <label>
        Lead Analyst Initials (required):
        <input type="text" bind:value={leadAnalyst} placeholder="e.g. JD" required />
      </label>

      <label>
        Project Description (optional):
        <textarea bind:value={projectDescription} placeholder="Enter description..."></textarea>
      </label>

      <label>
        File Upload (optional):
        <input type="file" multiple on:change={handleFileUpload} />
      </label>

      {#if uploadedFiles.length > 0}
        <ul>
          {#each uploadedFiles as file, index}
            <li>{file.name} <button on:click={() => removeFile(index)}>🗑️</button></li>
          {/each}
        </ul>
      {/if}

      <div style="display: flex; justify-content: space-between; margin-top: 1rem;">
        <button on:click={() => showDialog = false}>Cancel</button>
        <button on:click={createProject}>Create</button>
      </div>
    </div>
  </div>
</div>
{/if}

</div>