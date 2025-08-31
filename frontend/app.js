document.getElementById("riskForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const data = {
        steps: parseInt(document.getElementById("steps").value),
        sleep_hours: parseFloat(document.getElementById("sleep").value),
        food_intake: document.getElementById("food").value,
        heart_rate: parseInt(document.getElementById("hr").value)
    };

    const response = await fetch("http://127.0.0.1:8000/recommend/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();
    document.getElementById("results").textContent = JSON.stringify(result, null, 2);
});
