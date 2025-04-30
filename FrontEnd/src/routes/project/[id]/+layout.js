import { getApiBase } from '../../../config.js';

// No changes needed to how params/url are accessed here
export const load = async ({ params, fetch, url }) => {
    const projectId = params.id;
    const requesterId = url.searchParams.get("requester_id") || "";
    const initials = url.searchParams.get("initials") || "";
    let backendUrl = "http://localhost";
    if (typeof window !== "undefined") {
        backendUrl = sessionStorage.getItem("backendUrl") || "http://localhost";
    }
    try {
        const res = await fetch(`${backendUrl}:8000/project/${projectId}?requester_id=${requesterId}`);

        if (!res.ok) {
            let errorMsg = `API error: ${res.status}`;
            try {
                const errorData = await res.json();
                errorMsg = errorData.detail || `API error: ${res.status}`;
            } catch (e) { /* Ignore */ }
            console.error("\u274C Layout Load API returned error:", errorMsg);
            return {
                project: null,
                projectId,
                requesterId,
                initials,
                error: errorMsg
            };
        }

        const data = await res.json();

        let rawList = data.project.IPList;
        try {
            if (typeof rawList === "string") {
                rawList = JSON.parse(rawList);
            }
        } catch (e) {
            console.warn("⚠️ Layout Load Failed to parse IPList:", rawList);
            rawList = [];
        }
        data.project.IPList = Array.isArray(rawList) ? rawList : [];
        return {
            project: data.project,
            projectId,
            requesterId,
            initials,
            error: null
        };

    } catch (err) {
        console.error("\u274C Layout Load Failed to fetch project:", err);
        return {
            project: null,
            projectId,
            requesterId,
            initials,
            error: err.message || "Failed to connect to the API."
        };
    }
};