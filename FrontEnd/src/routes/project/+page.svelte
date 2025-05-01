<script lang="ts">
<<<<<<< HEAD
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/stores';
	import { currentUser } from '$lib/stores/user';
	import { get } from 'svelte/store';
	import '$lib/styles/trace.css';
=======
<<<<<<< HEAD
  import { onMount } from "svelte";
  import { goto } from "$app/navigation";
  import { currentUser } from "$lib/stores/user";
  import { get } from "svelte/store";
  import "$lib/styles/trace.css";
>>>>>>> 6a7c489 (Layout change)
  import JoinProjectButton from "$lib/components/JoinProjectButton.svelte";
  import {getApiBase} from "../../config.js";
=======
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/stores';
	import { currentUser } from '$lib/stores/user';
	import { get } from 'svelte/store';
	import '$lib/styles/trace.css';
>>>>>>> f1b479f (Lots of changes for some fixes)

<<<<<<< HEAD

=======
>>>>>>> 6a7c489 (Layout change)
	const user = get(currentUser);
	const id = get(page).params.id;

<<<<<<< HEAD
  let message = "";
  let showDialog = false;
  let joined = new Set<string>();
  let projects: { id: string; name: string; owner: string; isLocked: boolean; files: string[] }[] = [];
  let recentProjects: { id: string; name: string }[] = [];
  let backendUrl
  // Project creation fields
  let newProjectId = "";
  let newProjectName = "";
  let startDate = "";
  let startTime = "";
  let leadAnalyst = "";
  let projectDescription = "";
  let uploadedFiles: File[] = [];
=======
	let message = '';
	let showDialog = false;
	let backendUrl = 'http://localhost';

<<<<<<< HEAD
=======
	let projects: { id: string; name: string; owner: string; isLocked: boolean; files: string[] }[] =
		[];
	let recentProjects: { id: string; name: string }[] = [];
>>>>>>> f1b479f (Lots of changes for some fixes)
>>>>>>> 6a7c489 (Layout change)

	// Project creation fields
	let newProjectId = '';
	let newProjectName = '';
	let startDate = '';
	let startTime = '';
	let leadAnalyst = '';
	let projectDescription = '';
	let uploadedFiles: File[] = [];
<<<<<<< HEAD

	function handleFileUpload(event: Event) {
		const input = event.target as HTMLInputElement;
		if (input.files) uploadedFiles = Array.from(input.files);
	}
=======
>>>>>>> 6a7c489 (Layout change)

	function handleFileUpload(event: Event) {
		const input = event.target as HTMLInputElement;
		if (input.files) uploadedFiles = Array.from(input.files);
	}

<<<<<<< HEAD
  async function toggleLock(projectId: string, lock: boolean) {
  try {
    const res = await fetch(
      `${getApiBase()}/project/${projectId}/lock-toggle`,
      {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: user.id,
          initials: user.name,
          lock
        })
      }
    );
    const payload = await res.json();
    message = res.ok
      ? payload.message
      : payload.detail || "Failed to toggle lock.";
    if (res.ok) await loadProjects();
  } catch {
    message = "Failed to connect to server.";
  }
}

  onMount(()=>{
    backendUrl = sessionStorage.getItem("backendUrl") || "http://localhost";
  })
  async function createProject() {
    if (!newProjectName || !startDate || !startTime || !leadAnalyst) {
      message = "Please fill all required fields.";
      return;
    }
=======
	function removeFile(index: number) {
		uploadedFiles.splice(index, 1);
	}
>>>>>>> f1b479f (Lots of changes for some fixes)

	function resetCreateForm() {
		newProjectId = '';
		newProjectName = '';
		startDate = '';
		startTime = '';
		leadAnalyst = '';
		projectDescription = '';
		uploadedFiles = [];
	}

	async function createProject() {
		if (!newProjectName || !startDate || !startTime || !leadAnalyst) {
			message = 'Please fill all required fields.';
			return;
		}

		const payload = {
			name: newProjectName,
			owner: leadAnalyst,
			dateRange: [startDate, startDate],
			description: projectDescription,
			files: uploadedFiles.map((f) => f.name),
			IPList: [],
			isLocked: false,
			id: newProjectId || Math.random().toString(36).substring(2, 8)
		};

		try {
			const res = await fetch(`${backendUrl}:8000/project/create`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify(payload)
			});

			const data = await res.json();
			if (res.ok) {
				projects.push(payload);
				showDialog = false;
				message = `${data.message}`;
				resetCreateForm();
			} else {
				message = `${data.detail || 'Failed to create project.'}`;
			}
		} catch {
			message = 'Failed to connect to server.';
		}
	}

	async function loadProjects() {
		try {
			const res = await fetch(`${backendUrl}:8000/project`);
			const data = await res.json();
			if (Array.isArray(data)) projects = data;
		} catch {
			console.error('Failed to load projects');
		}
	}

	async function loadRecentProjects() {
		if (!user?.id) return;
		try {
			const res = await fetch(`${backendUrl}:8000/project/recent?user_id=${user.id}`);
			const data = await res.json();
			if (Array.isArray(data)) recentProjects = data;
		} catch {
			console.error('Failed to load recent projects.');
		}
	}

	async function openProject(projectId: string) {
		if (!user || !user.id) {
			message = 'Please log in first.';
			return;
		}

		try {
			await fetch(`${backendUrl}:8000/project/${projectId}/access`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ user_id: user.id })
			});
		} catch {
			console.warn('Access logging failed.');
		}

		goto(`/project/${projectId}?requester_id=${user.id}&initials=${user.name}`);
	}

<<<<<<< HEAD
  async function loadJoinedProjects() {
  if (!user?.id) return;
  try {
    const res = await fetch(`${getApiBase()}/project/joined?user_id=${user.id}`
    );
    if (!res.ok) throw new Error(await res.text());
    const joinedList = await res.json() as { id: string; name: string }[];
    joinedList.forEach(p => joined.add(p.id));
  } catch (e) {
    console.error("Failed to load joined projects:", e);
  }
}


  onMount(async () => {
  await loadProjects();
  await loadRecentProjects();
  await loadJoinedProjects();
  joined = new Set(joined);
});
=======
	onMount(() => {
		backendUrl = sessionStorage.getItem('backendUrl') || 'http://localhost';
		loadProjects();
		loadRecentProjects();
	});
>>>>>>> f1b479f (Lots of changes for some fixes)
</script>

<div>
	{#if user}
		<p class="message">👤 Logged in as <strong>{user.name}</strong> (Role: {user.role})</p>
	{:else}
		<p class="message">No user found. <a href="/role-selector">Select your role</a></p>
	{/if}

<<<<<<< HEAD
  <div class="header-bar">
    <h1>Project Selection</h1>
    <div class="nav-buttons">
      <script lang="ts">
        import { page } from '$app/stores';
        import { get } from 'svelte/store';
      
        const id = get(page).params.id;
      </script>
      
      <a href={'/project/${id}/tools/db_enumerator'}><button>Database Enumerator</button></a>
      <a href={'/project/${id}/tools/sql-injection'}><button>SQL Injection</button></a><br><br>
=======
	<div class="header-bar">
		<h1>TRACE System</h1>
		<div class="nav-buttons">
			<a href={`/project/${id}/tools/db_enumerator`}><button>Database Enumerator</button></a>
			<a href={`/project/${id}/tools/sql-injection`}><button>SQL Injection</button></a><br /><br />
>>>>>>> f1b479f (Lots of changes for some fixes)

			<button on:click={() => (showDialog = true)}>+ Create Project</button>
			<button
				on:click={() => {
					const dataStr = JSON.stringify(projects, null, 2);
					const blob = new Blob([dataStr], { type: 'application/json' });
					const url = URL.createObjectURL(blob);
					const a = document.createElement('a');
					a.href = url;
					a.download = 'projects.json';
					a.click();
					URL.revokeObjectURL(url);
				}}>Export</button
			>

			<label class="file-upload-label">
				Import
				<input
					type="file"
					accept="application/json"
					on:change={(e) => {
						const input = e.target as HTMLInputElement;
						const file = input.files?.[0];
						if (!file) return;

						const reader = new FileReader();
						reader.onload = (e) => {
							try {
								const imported = JSON.parse(e.target?.result as string);
								if (Array.isArray(imported)) {
									projects = imported;
									message = 'Projects imported successfully.';
								} else {
									message = 'Invalid JSON format.';
								}
							} catch {
								message = 'Failed to parse JSON.';
							}
						};
						reader.readAsText(file);
					}}
				/>
			</label>
		</div>
	</div>

	{#if message}
		<div class="message">{message}</div>
	{/if}

<<<<<<< HEAD
  <div class="all-projects">
    <h2>All Projects</h2>
    <table>
      <thead>
        <tr>
          <th>Name</th>
          <th>ID</th>
          <th>Lead</th>
          <th>Status</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        {#each projects as p}
          <tr>
            <td>{p.name}</td>
            <td>{p.id}</td>
            <td>{p.owner}</td>
            <td>{p.isLocked ? "Locked" : "Unlocked"}</td>
            <td class="actions-cell">
              <!-- only the owner sees Lock/Unlock -->
              {#if user.role !== 'analyst' && user.name === p.owner}
                {#if p.isLocked}
                  <button on:click={() => toggleLock(p.id, false)}>Unlock</button>
                {:else}
                  <button on:click={() => toggleLock(p.id, true)}>Lock</button>
                {/if}
              {/if}

              <!-- then Join or Open -->
              {#if !joined.has(p.id)}
                <JoinProjectButton
                  projectId={p.id}
                  userInitials={user.name}
                  on:joined={() => {
                    joined.add(p.id);
                    joined = new Set(joined);
                  }}
                />
              {:else}
                <button on:click={() => openProject(p.id)}>Open</button>
              {/if}
            </td>
          </tr>
        {/each}
      </tbody>
    </table>
    {#if user && user.role !== 'analyst'}
    <a href="/project-delete">
      <button style="background-color: #dc2626; color: white; margin-top: 1rem;">
        Manage/Delete Projects
      </button>
    </a>
  {/if}
  </div>
=======
	{#if recentProjects.length > 0}
		<div class="recent-projects">
			<h2>Recently Accessed Projects</h2>
			<ul>
				{#each recentProjects as proj}
					<li>{proj.name} <button on:click={() => openProject(proj.id)}>Open</button></li>
				{/each}
			</ul>
		</div>
	{/if}
>>>>>>> f1b479f (Lots of changes for some fixes)

	<div class="all-projects">
		<h2>All Projects</h2>
		<table>
			<thead>
				<tr>
					<th>Name</th>
					<th>ID</th>
					<th>Lead</th>
					<th>Status</th>
					<th></th>
				</tr>
			</thead>
			<tbody>
				{#each projects as p}
					<tr>
						<td>{p.name}</td>
						<td>{p.id}</td>
						<td>{p.owner}</td>
						<td>{p.isLocked ? 'Locked' : 'Unlocked'}</td>
						<td><button on:click={() => openProject(p.id)}>Open</button></td>
					</tr>
				{/each}
			</tbody>
		</table>
		<a href="/project-delete">
			<button style="background-color: #dc2626; color: white; margin-top: 1rem;">
				Manage/Delete Projects
			</button>
		</a>
	</div>

	{#if showDialog}
		<div class="modal">
			<div class="modal-content">
				<h3>Create Project</h3>
				<button on:click={() => (showDialog = false)} style="float: right;">✖</button>
				<label>Project Name: <input type="text" bind:value={newProjectName} /></label>
				<label>Start Date: <input type="date" bind:value={startDate} /></label>
				<label>Start Time: <input type="time" bind:value={startTime} /></label>
				<label>Lead Analyst Initials: <input type="text" bind:value={leadAnalyst} /></label>
				<label>Description: <textarea bind:value={projectDescription}></textarea></label>
				<label>File Upload: <input type="file" multiple on:change={handleFileUpload} /></label>

				{#if uploadedFiles.length > 0}
					<ul>
						{#each uploadedFiles as file, i}
							<li>{file.name} <button on:click={() => removeFile(i)}>🗑️</button></li>
						{/each}
					</ul>
				{/if}

				<div style="display: flex; justify-content: space-between; margin-top: 1rem;">
					<button on:click={() => (showDialog = false)}>Cancel</button>
					<button on:click={createProject}>Create</button>
				</div>
			</div>
		</div>
	{/if}
</div>

<style>
	@media (prefers-color-scheme: dark) {
		tr,
		.header-bar {
			background: #1d282c;
		}
		p {
			color: white;
		}
		.modal-content {
			background: #243136;
		}
		.modal-content input,
		.modal-content textarea {
			background: #243136;
			color: white;
		}
	}
</style>
