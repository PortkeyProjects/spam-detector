
async function askAI(){
  watr = document.getElementById("userInput").value

  const rat = await fetch("/ask", {
    method : "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({"query": watr})
  })

  const result = await rat.json();
  document.getElementById("response").innerText = "ai: " + result.prediction
}