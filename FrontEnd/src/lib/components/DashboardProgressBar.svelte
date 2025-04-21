<script>
    import {onMount} from "svelte";
    import {goto} from "$app/navigation";

    let props = $props()
    // let toolName = props.toolsName;
    let toolName = "crawler"
    let projectID = props.projectID
    let color =  $state("#4aa6b0");
    let progress = $state();
    progress = props.progress;
    let toolStatus = $state("Loading");
    let intervalId;
    onMount(async () => {
        intervalId = setInterval(async () => {
            const response = await fetch(`http://127.0.0.1:8000/${projectID}/${toolName}/status`);
            if (response.status !== 200) {
                throw Error(response.statusText);
            }
            const status = await response.json();
            progress = status.progress;
            toolStatus = status.status;
            if (status.status === "Failed" || status.status === "No running") {
                color = "#fa2424"
                clearInterval(intervalId);
            } else {
                if(progress!==0) {
                    if (status.status === "Complete") {
                        color = "#6fc287"
                        clearInterval(intervalId);
                    }
                }
            }
        }, 1000);
    });
</script>
<div class="tool-progress">
    <div class="progress-bar-wrapper">
        <div class="progress-container">
            <div class="progress-bar" style="width: {progress}%; background: {color};"></div>
        </div>
    </div>
    <div class="progress-label">
        {progress}% <span style="color: {color}">{toolStatus}</span>
    </div>
</div>

<style>
    .progress-container {
        width: 20vw;
        height: 10px;
        background: #ddd;
        border-radius: 5px;
        overflow: hidden;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    .progress-bar {
        height: 100%;
        width: 0;
        transition: width 0.7s ease-in-out;
    }
    .progress-bar-wrapper{
        display: flex;
        flex-direction: column;
        width: 100%;
        align-items: center;
    }
</style>