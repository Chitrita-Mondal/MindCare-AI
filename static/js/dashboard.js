
// MindCare AI - Dashboard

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


    // Connect the analysis page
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
                const csrfResponse = await fetch("/api/auth/csrf-token", {
                    credentials: "same-origin"
                });

                if (!csrfResponse.ok) {
                    throw new Error("Could not obtain security token.");
                }

                const csrfData = await csrfResponse.json();

                const response = await fetch("/api/auth/logout", {
                    method: "POST",
                    credentials: "same-origin",
                    headers: {
                        "X-CSRFToken": csrfData.csrf_token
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
