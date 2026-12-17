
// MindCare AI - Authentication

async function getCsrfToken() {
    const response = await fetch("/api/auth/csrf-token", {
        credentials: "same-origin"
    });

    if (!response.ok) {
        throw new Error("Unable to obtain security token.");
    }

    const data = await response.json();
    return data.csrf_token;
}


// LOGIN
const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const message = document.getElementById("loginMessage");
        message.textContent = "Logging in...";

        try {
            const csrfToken = await getCsrfToken();

            const response = await fetch("/api/auth/login", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify({
                    email: document.getElementById("email").value,
                    password: document.getElementById("password").value
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Login failed.");
            }

            message.textContent = "Login successful! Redirecting...";

            window.location.href = "/dashboard";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}


// REGISTER
const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const message = document.getElementById("registerMessage");
        message.textContent = "Creating your account...";

        try {
            const csrfToken = await getCsrfToken();

            const response = await fetch("/api/auth/register", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify({
                    username: document.getElementById("username").value,
                    email: document.getElementById("email").value,
                    password: document.getElementById("password").value
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Registration failed.");
            }

            message.textContent = "Account created! Redirecting to login...";

            window.location.href = "/login";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}

document.querySelectorAll("[data-password-toggle]").forEach(button => {

    button.addEventListener("click", function () {

        const inputId = this.dataset.passwordToggle;
        const passwordInput = document.getElementById(inputId);

        if (!passwordInput) return;

        const isHidden = passwordInput.type === "password";

        passwordInput.type = isHidden ? "text" : "password";

        this.textContent = isHidden ? "Hide" : "Show";

        this.setAttribute(
            "aria-label",
            isHidden ? "Hide password" : "Show password"
        );

        this.setAttribute(
            "aria-pressed",
            String(isHidden)
        );
    });

});
