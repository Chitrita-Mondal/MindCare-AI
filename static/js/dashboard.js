// MindCare AI - Dashboard (also used for login check and logout on other pages)

async function getDashboardCsrfToken() {
    const response = await fetch("/api/auth/csrf-token", {
        credentials: "same-origin"
    });

    if (!response.ok) {
        throw new Error("Could not obtain security token.");
    }

    const data = await response.json();
    return data.csrf_token;
}


document.addEventListener("DOMContentLoaded", async function () {

    // Load the logged-in user's information
    try {
        const response = await fetch("/api/auth/me", {
            credentials: "same-origin"
        });

        const data = await response.json();

        if (!response.ok || !data.authenticated) {
            window.location.href = "/login";
            return;
        }

        const usernameElement = document.getElementById("username");

        if (usernameElement) {
            usernameElement.textContent = data.user.username;
        }

    } catch (error) {
        console.error("Unable to load user information:", error);
    }


    // Connect page links
    const analysisLink = document.getElementById("analysisLink");

    if (analysisLink) {
        analysisLink.href = "/analysis";
    }

    const dashboardLink = document.getElementById("dashboardLink");

    if (dashboardLink) {
        dashboardLink.href = "/dashboard";
    }


    // Logout
    const logoutButton = document.getElementById("logoutBtn");

    if (logoutButton) {
        logoutButton.addEventListener("click", async function () {

            try {
                const csrfToken = await getDashboardCsrfToken();

                const response = await fetch("/api/auth/logout", {
                    method: "POST",
                    credentials: "same-origin",
                    headers: {
                        "X-CSRFToken": csrfToken
                    }
                });

                if (!response.ok) {
                    throw new Error("Logout failed.");
                }

                window.location.href = "/login";

            } catch (error) {
                alert(error.message);
            }

        });
    }

});