const otpForm = document.getElementById("otpForm");

otpForm.addEventListener("submit", async (e) => {

    e.preventDefault();

    const otp = document.getElementById("otp").value.trim();

    const email = localStorage.getItem("email");

    const result = await apiRequest("/auth/verify-otp", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            email,
            otp

        })

    });

    if(result.ok){

        alert("Email verified successfully.");

        localStorage.removeItem("email");

        window.location.href="login.html";

    }

    else{

        alert(result.data.detail);

    }

});