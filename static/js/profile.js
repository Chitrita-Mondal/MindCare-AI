// MindCare AI - Profile page

async function getProfileCsrfToken() {
    const response = await fetch("/api/auth/csrf-token", {
        credentials: "same-origin"
    });

    if (!response.ok) {
        throw new Error("Unable to obtain security token.");
    }

    const data = await response.json();
    return data.csrf_token;
}


async function postJson(url, body) {
    const csrfToken = await getProfileCsrfToken();

    const response = await fetch(url, {
        method: "POST",
        credentials: "same-origin",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": csrfToken
        },
        body: JSON.stringify(body)
    });

    let data = {};

    try {
        data = await response.json();
    } catch (e) {
        throw new Error("Server error (" + response.status + "). Please try again.");
    }

    if (!response.ok) {
        throw new Error(data.error || "Request failed.");
    }

    return data;
}


// Load profile details
async function loadProfile() {
    const usernameEl = document.getElementById("profileUsername");
    const emailEl = document.getElementById("profileEmail");
    const sinceEl = document.getElementById("profileSince");

    try {
        const response = await fetch("/api/account/profile", {
            credentials: "same-origin"
        });

        // Only go to login if the user is really logged out
        if (response.status === 401) {
            window.location.href = "/login";
            return;
        }

        if (!response.ok) {
            throw new Error("Server returned " + response.status);
        }

        const data = await response.json();

        usernameEl.textContent = data.username;
        emailEl.textContent = data.email;
        sinceEl.textContent = data.member_since;

    } catch (error) {
        console.error("Unable to load profile:", error);
        usernameEl.textContent = "Unavailable";
        emailEl.textContent = "Unavailable";
        sinceEl.textContent = "Unavailable";
    }
}

loadProfile();


// Change password
const changeBtn = document.getElementById("changePasswordBtn");

if (changeBtn) {
    changeBtn.addEventListener("click", async function () {
        const message = document.getElementById("passwordMessage");
        const currentPassword = document.getElementById("currentPassword").value;
        const newPassword = document.getElementById("newPassword").value;
        const confirmPassword = document.getElementById("confirmPassword").value;

        if (!currentPassword || !newPassword || !confirmPassword) {
            message.textContent = "Please fill in all three password fields.";
            return;
        }

        if (newPassword !== confirmPassword) {
            message.textContent = "New passwords do not match.";
            return;
        }

        message.textContent = "Changing password...";

        try {
            const data = await postJson("/api/account/change-password", {
                current_password: currentPassword,
                new_password: newPassword,
                confirm_password: confirmPassword
            });

            message.textContent = data.message;
            document.getElementById("currentPassword").value = "";
            document.getElementById("newPassword").value = "";
            document.getElementById("confirmPassword").value = "";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}


// Delete account
const deleteBtn = document.getElementById("deleteAccountBtn");

if (deleteBtn) {
    deleteBtn.addEventListener("click", async function () {
        const message = document.getElementById("deleteMessage");
        const confirmText = document.getElementById("deleteConfirm").value.trim();
        const password = document.getElementById("deletePassword").value;

        if (confirmText !== "DELETE") {
            message.textContent = "Please type DELETE exactly to confirm.";
            return;
        }

        if (!password) {
            message.textContent = "Please enter your password.";
            return;
        }

        message.textContent = "Deleting your account...";

        try {
            await postJson("/api/account/delete", {
                confirm: confirmText,
                password: password
            });

            message.textContent = "Account deleted. Redirecting...";
            setTimeout(() => { window.location.href = "/"; }, 1200);

        } catch (error) {
            message.textContent = error.message;
        }
    });
}