<script>
// @ts-nocheck

    export let credentials = [];
  </script>
  
  <div class="table-wrapper">
    <table class="results-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Usernames</th>
          <th>Passwords</th>
        </tr>
      </thead>
      <tbody>
        {#each credentials as row, index}
          <tr>
            <td>{index + 1}</td>
            <td>{row.username}</td>
            <td>{row.password}</td>
          </tr>
        {/each}
      </tbody>
    </table>
  </div>
  
  <style>
    .table-wrapper {
      overflow-x: auto;
      padding: 0 2rem;
    }
  
    .results-table {
      width: 100%;
      max-width: 80%;
      border-collapse: collapse;
      margin: auto;
    }
  
    th, td {
      text-align: left;
      padding: 0.5rem 1rem;
    }
  
    thead {
      background-color: rgba(74, 166, 176, 0.6);
    }
  
    tr:nth-child(even) {
      background-color: #f2f2f2;
    }
  </style>
  