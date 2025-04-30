<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/stores';
	import { get } from 'svelte/store';

	const { id: projectId } = get(page).params;

	let scanResults: any[] = [];
	let testingType = '';

	function getBackendUrl(): string {
		if (typeof window !== 'undefined') {
			return sessionStorage.getItem('backendUrl') || 'http://localhost:8000';
		}
		return 'http://localhost:8000';
	}

	async function fetchResults() {
		try {
			const res = await fetch(`${getBackendUrl()}/tools/sql-injection/results`);
			const data = await res.json();
			scanResults = data.results;
		} catch (err) {
			console.error('❌ Failed to fetch results:', err);
		}
	}

	onMount(() => {
		testingType = localStorage.getItem('testingType') || 'Unknown';
		fetchResults();
	});
</script>

<div class="page">
	<div class="header">
		<h1 class="title">SQL Injection Results</h1>

		<div class="steps">
			<div class="step">Configuration</div>
			<div class="line"></div>
			<div class="step">Running</div>
			<div class="line"></div>
			<div class="step active">Results</div>
		</div>
	</div>

	<div class="summary">
		<p class="summary-item"><strong>Testing Type:</strong> {testingType}</p>
		<p class="summary-item">
			<strong>Detected Vulnerabilities:</strong>
			{scanResults.filter((r) => r.vulnerable).length}
		</p>
		<p class="summary-item"><strong>Total Requests:</strong> {scanResults.length}</p>
	</div>

	<div class="table-container">
		<table class="w-full">
			<thead>
				<tr>
					<th>#</th>
					<th>Parameter</th>
					<th>Payload</th>
					<th>Status</th>
					<th>Length</th>
					<th>Vulnerable</th>
				</tr>
			</thead>
			<tbody>
				{#each scanResults as result}
					<tr class={result.vulnerable ? 'vulnerable' : ''}>
						<td>{result.id}</td>
						<td>{result.parameter}</td>
						<td>{result.payload}</td>
						<td>{result.status}</td>
						<td>{result.length}</td>
						<td>{result.vulnerable ? 'Vulnerable' : 'Not Vulnerable'}</td>
					</tr>
				{/each}
			</tbody>
		</table>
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

	.summary {
		margin-top: 2rem;
		color: white;
		font-weight: 600;
	}

	.summary-item {
		margin-bottom: 0.5rem;
	}

	.table-container {
		overflow-x: auto;
		background: white;
		padding: 1rem;
		border-radius: 0.75rem;
		box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
		margin-top: 2rem;
	}

	table {
		width: 100%;
		border-collapse: collapse;
	}

	th {
		background: #3b82f6;
		color: white;
		text-align: left;
		padding: 0.75rem;
	}

	td {
		padding: 0.75rem;
		border-top: 1px solid #d1d5db;
		color: black;
	}

	tr:nth-child(even) {
		background: #f9fafb;
	}

	tr.vulnerable {
		background-color: #ffe4e6; /* Light red for vulnerable rows */
	}
</style>
