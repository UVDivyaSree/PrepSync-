const registerForm = document.getElementById("registerForm");

registerForm.addEventListener("submit", async function (e) {

    e.preventDefault();

    const full_name = document.getElementById("fullName").value.trim();

    const email = document.getElementById("email").value.trim();

    const password = document.getElementById("password").value;

    const confirmPassword = document.getElementById("confirmPassword").value;

    if (password !== confirmPassword) {

        alert("Passwords do not match.");

        return;

    }

    const result = await apiRequest("/auth/register", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            full_name: full_name,
            email: email,
            password: password

        })

    });

    if (!result) return;

    if (result.ok) {

        localStorage.setItem("email", email);

        alert("Registration successful.\nOTP sent to your email.");

        window.location.href = "verify-otp.html";

    }

    else {

        alert(result.data.detail);

    }

});