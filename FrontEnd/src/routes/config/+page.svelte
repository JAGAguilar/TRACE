<script>
let saveConfig = ()=>{
    let backendUrl = data.get("backendUrl") ? data.get("backendUrl") : "localhost"
}
</script>

<div class="page-wrapper">
    <div class="config-container">
        <form class="crawler-form" onsubmit={saveConfig}>
            <div class="form-group">
                <label for="TargetURL">Target URL *</label>
                <input type="url" id="TargetURL" name="TargetURL" required />
            </div>
        </form>
    </div>
</div>
