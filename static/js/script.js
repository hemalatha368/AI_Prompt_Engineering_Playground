async function generatePrompt() {

    const technique = document.getElementById("technique").value;
    const userInput = document.getElementById("userInput").value;
    const result = document.getElementById("result");
    const loading = document.getElementById("loading");

    if (userInput.trim() === "") {
        result.textContent = "Please enter a task first.";
        return;
    }

    loading.style.display = "block";
    result.textContent = "";

    try {

        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                technique: technique,
                task: userInput
            })
        });

        const data = await response.json();

        if (data.success) {
            result.textContent = data.prompt;
        } else {
            result.textContent = data.error;
        }

    } catch (error) {

        result.textContent =
            "Error connecting to the server.";

        console.error(error);

    } finally {

        loading.style.display = "none";
    }
}
    function copyPrompt() {
    const prompt = document.getElementById("result").innerText;

    navigator.clipboard.writeText(prompt);

    alert("Prompt copied to clipboard!");
}
function clearAll() {
    document.getElementById("userInput").value = "";
    document.getElementById("result").innerText = "";
}