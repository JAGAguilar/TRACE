<script>
import {onMount} from "svelte";
let backendUrl = $state()
backendUrl = sessionStorage.getItem("backendUrl") || "http://localhost";
let currBackendIP = $state()
let connected = $state(false)
let saveConfig = (event)=>{
    const data = new FormData(event.currentTarget);
    backendUrl = data.get("backendUrl") ? data.get("backendUrl") : "localhost"
    sessionStorage.setItem("backendUrl", backendUrl);
}
onMount(()=>{
    fetch(`${backendUrl}:8000/ip`)
        .then(res => {
            if (!res.ok) throw new Error();
            connected = true
            currBackendIP = backendUrl
        })
        .catch(() => {
            connected = false
            currBackendIP = "Not Found"
        });
})
</script>

<div class="page-wrapper">
    <div class="config-container">
        <form class="crawler-form" onsubmit={saveConfig}>
            {#if connected}
            <div class="form-group">
                <label for="TargetURL">Current Backend URL (Use this to connect with another computer)</label>
                <input type="url" id="TargetURL" name="TargetURL" required value={currBackendIP} disabled/>
            </div>
                    {:else}
                <div class="form-group">
                    <label for="TargetURL">Backend URL</label>
                    <input type="url" id="TargetURL" name="TargetURL" required/>
                </div>
                <button type="submit">Save</button>
                    {/if}
        </form>
    </div>
</div>
