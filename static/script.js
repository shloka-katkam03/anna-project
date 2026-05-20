async function getAdvice() {

    let symptom =
    document.getElementById("symptomInput").value;

    let response =
    document.getElementById("response");

    response.innerHTML = "🤖 Thinking...";

    try {

        let res = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: symptom
            })

        });

        let data = await res.json();

        response.innerHTML = data.reply;

    } catch(error) {

        response.innerHTML = "Error connecting to AI";

        console.log(error);
    }
}