function generate(type){

let idea = prompt("Enter your business idea:");

if(!idea){
alert("Please enter an idea");
return;
}

fetch(`/generate?type=${type}&idea=${idea}`)

.then(response => response.json())

.then(data => {

document.getElementById("resultBox").innerHTML =
"<h2>AI Result</h2><p>"+data.result+"</p>";

})

.catch(error => console.log(error));

}