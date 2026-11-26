const consoleOutput = document.getElementById("c-out");
const consoleFrame = document.getElementById("console-frame");

function addConsoleOutput(text, color="#b2d7ee") {
  const line = document.createElement("div");
  line.textContent = text;
  line.style.color = color;
  consoleOutput.appendChild(line);

  consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

let currentOperatingMode = 0;
let currentUserMode = 0;
let currentEquationMode = 0;

let inputsArray = [];
let inputsOrder = 0;

function resetInputs () {
  inputsArray = [];
  inputsOrder = 0;
}

function resetAllInputs () {
  resetInputs();
  currentUserMode = 0;
}

const userInput = document.getElementById("user-input");

userInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    event.preventDefault(); 

    const command = userInput.value.trim();
    if (command !== "") {
      addConsoleOutput("> " + command); 
      userInput.value = ""; 

      switch (currentUserMode) {
        case 0:
          switch (command.toLowerCase()) {
            case "reload":
              window.location = "";
              break;
          }
          break;
      }

      consoleFrame.scrollTop = consoleFrame.scrollHeight;
    }
  }
});