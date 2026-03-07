async function predict(){

const data = {

age: parseInt(document.getElementById("age").value),
gender: document.getElementById("gender").value,
heart_rate: parseFloat(document.getElementById("heart_rate").value),
blood_pressure: parseFloat(document.getElementById("blood_pressure").value),
lactate: parseFloat(document.getElementById("lactate").value),
respiratory_rate: parseFloat(document.getElementById("respiratory_rate").value)

}

const result = await sendPrediction(data)

// show risk score
document.getElementById("risk").innerText =
"Risk Score: " + result.sepsis_risk.toFixed(2)

// show prediction
document.getElementById("label").innerText =
"Prediction: " + result.prediction


// risk bar
let riskPercent = result.sepsis_risk * 100
let bar = document.getElementById("riskBar")

bar.style.width = riskPercent + "%"

if(result.sepsis_risk > 0.7){
bar.classList.add("highRisk")
}else{
bar.classList.remove("highRisk")
}


// ⭐ ADD ALERT MESSAGE HERE

if(result.sepsis_risk > 0.7){
document.getElementById("alert").innerText =
"⚠️ High Sepsis Risk – Immediate clinical attention required"
}else{
document.getElementById("alert").innerText =
"Patient vitals within safer range"
}

}
// Feature importance visualization

let featureBox = document.getElementById("featureBox")
featureBox.innerHTML = ""

result.top_features.forEach(f => {

let percent = f.score * 100

let item = document.createElement("div")
item.className = "featureItem"

item.innerHTML = `
<p>${f.name} (${percent.toFixed(0)}%)</p>
<div class="featureBar" style="width:${percent}%"></div>
`

featureBox.appendChild(item)

})