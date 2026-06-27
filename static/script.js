async function getQuote(){

try{

const response = await fetch("http://127.0.0.1:5000/quote");

const data = await response.json();

document.getElementById("quote").innerHTML =
`"${data.text}"`;

document.getElementById("author").innerHTML =
`- ${data.author}`;

}
catch{

document.getElementById("quote").innerHTML =
"Unable to load quote.";

document.getElementById("author").innerHTML = "";
}

}

window.onload = getQuote;