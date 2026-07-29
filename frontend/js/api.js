const BASE_URL = "http://127.0.0.1:8000";

async function apiRequest(endpoint, options = {}) {

    try {

        const response = await fetch(BASE_URL + endpoint, options);

        const data = await response.json();

        return {
            ok: response.ok,
            status: response.status,
            data: data
        };

    }

    catch (error) {

        console.error(error);

        alert("Cannot connect to server.");

        return null;

    }

}