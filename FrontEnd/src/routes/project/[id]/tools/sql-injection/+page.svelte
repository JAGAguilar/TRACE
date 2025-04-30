<script lang="ts">
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/stores';
	import { get } from 'svelte/store';

	const { id: projectId } = get(page).params;
	let testingType = 'Basic SQL Injection';
	let errorMessage = '';

	let targetUrl = '';
	let port = '';
	let username = '';
	let password = '';
	let enumerationLevel = '';
	let timeout = '';
	let additionalParams = '';
	let databaseEnumeration = false;

	let backendUrl = 'http://localhost:8000';

	// ✅ Safely set backend URL after mount (avoids SSR errors)
	onMount(() => {
		if (typeof window !== 'undefined') {
			backendUrl = sessionStorage.getItem('backendUrl') || 'http://localhost:8000';
		}
	});

	function validateInputs() {
		return targetUrl && port && enumerationLevel && timeout !== null;
	}

	async function startScan() {
		if (!validateInputs()) {
			errorMessage = '❌ Please complete all required fields.';
			return;
		}

		try {
			const res = await fetch(`${backendUrl}/tools/sql-injection/start`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					projectId,
					targetUrl,
					port,
					username,
					password,
					enumerationLevel,
					timeout,
					additionalParams,
					databaseEnumeration
				})
			});

			if (!res.ok) {
				errorMessage = '❌ Failed to start scan.';
				return;
			}

			goto(`/project/${projectId}/tools/sql-injection/running`);
		} catch (error) {
			errorMessage = '❌ Network error while starting scan.';
			console.error(error);
		}
	}
</script>

<div class="page">
	<div class="header">
		<h1 class="title">SQL Injection</h1>
		<div class="steps">
			<div class="step active">Configuration</div>
			<div class="line"></div>
			<div class="step">Running</div>
			<div class="line"></div>
			<div class="step">Results</div>
		</div>
	</div>

	<div class="form-container">
		<p class="section-title">Configuration</p>

		<div class="toggle-container">
			<label class="switch">
				<input type="checkbox" bind:checked={databaseEnumeration} />
				<span class="slider round"></span>
			</label>
			<span class="toggle-label">Database Enumeration</span>
		</div>

		<div class="form-grid">
			<div class="form-group">
				<label for="targetUrl">Target URL <span class="required">*</span></label>
				<input
					id="targetUrl"
					type="text"
					placeholder="Enter Target URL"
					bind:value={targetUrl}
					class="input"
				/>
			</div>

			<div class="form-group">
				<label for="port">Port <span class="required">*</span></label>
				<input id="port" type="text" placeholder="Enter Port" bind:value={port} class="input" />
			</div>

			<div class="form-group">
				<label for="username">Database Username</label>
				<input id="username" type="text" placeholder="admin" bind:value={username} class="input" />
			</div>

			<div class="form-group">
				<label for="password">Database Password</label>
				<input
					id="password"
					type="password"
					placeholder="password"
					bind:value={password}
					class="input"
				/>
			</div>

			<div class="form-group">
				<label for="enumerationLevel">Enumeration Level</label>
				<input
					id="enumerationLevel"
					type="text"
					placeholder="Basic"
					bind:value={enumerationLevel}
					class="input"
				/>
			</div>

			<div class="form-group">
				<label for="timeout">Time Out</label>
				<input
					id="timeout"
					type="number"
					placeholder="30 seconds"
					bind:value={timeout}
					class="input"
				/>
			</div>

			<div class="form-group">
				<label for="additionalParams">Additional Parameters (if applicable)</label>
				<input
					id="additionalParams"
					type="text"
					placeholder="NULL"
					bind:value={additionalParams}
					class="input"
				/>
			</div>
		</div>

		{#if errorMessage}
			<p class="text-red-500 mt-4">{errorMessage}</p>
		{/if}

		<button
			on:click={startScan}
			class="bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 mt-6 rounded"
		>
			Start
		</button>
	</div>
</div>

<style>
	.page {
		display: flex;
		flex-direction: column;
		padding: 2rem;
		min-height: 100vh;
	}

	.header {
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	.title {
		font-size: 2rem;
		font-weight: bold;
		color: white;
	}

	.steps {
		display: flex;
		align-items: center;
		gap: 0.5rem;
	}

	.step {
		padding: 0.5rem 1rem;
		border-radius: 9999px;
		background: #d1d5db;
		font-weight: bold;
		font-size: 0.9rem;
	}

	.step.active {
		background: #3b82f6;
		color: white;
	}

	.line {
		height: 2px;
		width: 40px;
		background: #d1d5db;
	}

	.form-container {
		margin-top: 3rem;
		max-width: 600px;
		width: 100%;
		margin-left: auto;
		margin-right: auto;
		background: transparent;
		padding: 2rem;
		border-radius: 1rem;
	}

	.form-group {
		display: flex;
		flex-direction: column;
		margin-bottom: 1.5rem;
	}

	label {
		color: white;
		font-weight: 600;
		margin-bottom: 0.5rem;
	}

	.input {
		border: 1px solid #ccc;
		padding: 0.5rem;
		border-radius: 0.375rem;
		background: transparent;
		color: white;
	}

	.input::placeholder {
		color: #aaa;
	}

	.section-title {
		font-weight: bold;
		color: white;
		margin-bottom: 1rem;
		font-size: 1.25rem;
	}

	.required {
		color: red;
	}

	.toggle-container {
		display: flex;
		align-items: center;
		gap: 0.75rem;
		margin-bottom: 2rem;
	}

	.toggle-label {
		font-weight: 600;
		color: white;
		line-height: 1;
	}

	.switch {
		position: relative;
		display: inline-block;
		width: 40px;
		height: 20px;
	}

	.switch input {
		opacity: 0;
		width: 0;
		height: 0;
	}

	.slider {
		position: absolute;
		cursor: pointer;
		top: 0;
		left: 0;
		right: 0;
		bottom: 0;
		background-color: #ccc;
		transition: 0.4s;
		border-radius: 34px;
	}

	.slider:before {
		position: absolute;
		content: '';
		height: 16px;
		width: 16px;
		left: 2px;
		bottom: 2px;
		background-color: white;
		transition: 0.4s;
		border-radius: 50%;
	}

	input:checked + .slider {
		background-color: #06b12b;
	}

	input:checked + .slider:before {
		transform: translateX(20px);
	}
</style>
