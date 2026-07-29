const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function (e) {

    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    const formData = new URLSearchParams();

    formData.append("username", email);
    formData.append("password", password);

    const result = await apiRequest("/auth/login", {

        method: "POST",

        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },

        body: formData

    });

    console.log("Result:", result);

    if (!result) return;

    console.log("Result OK:", result.ok);

    if (result.ok) {

        console.log("JWT:", result.data.access_token);

        localStorage.setItem("token", result.data.access_token);

        alert("Login Successful!");

        window.location.href = "dashboard.html";

    }

    else {

        console.log("Error:", result.data);

        alert(result.data.detail);

    }

});