async function predictData() {

    const year = document.getElementById("year").value;
    const month = document.getElementById("month").value;

    const response = await fetch("http://127.0.0.1:8000/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            year: parseInt(year),
            month: parseInt(month)
        })
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        "Predicted Admission: " + data.prediction;
}