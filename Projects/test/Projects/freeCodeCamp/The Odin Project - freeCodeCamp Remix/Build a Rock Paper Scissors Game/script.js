const hand = ['rock', 'paper', 'scissors'];
let humanScore = 0;
let computerScore = 0;

function getComputerChoice() {
  return hand[Math.floor(Math.random() * 3)];
}

function getHumanChoice() {
  return prompt("Enter rock, paper, or scissors:").toLowerCase();
} 

function playRound (humanChoice, computerChoice) {
  humanChoice = humanChoice.toLowerCase();
  if (humanChoice === computerChoice){
    return "It's a tie!";
  }

  else if ((humanChoice === "rock" && computerChoice === "scissors") || (humanChoice === "paper" && computerChoice === "rock") || (humanChoice === "scissors" && computerChoice === "paper")) { 
    humanScore++;
    return `You win! ${humanChoice} beats ${computerChoice}`;
  }

  else {
    computerScore++;
    return `You lose! ${computerChoice} beats ${humanChoice}`;
  }
}

function playGame () {
  humanScore = 0;
  computerScore = 0;

  for (let i = 0; i < 3; i++) {
    let humanChoice = getHumanChoice();
    let computerChoice = getComputerChoice();

    playRound(humanChoice, computerChoice);
  }

  if (humanScore > computerScore) {
    return "You win the game!"
  }

  else if (computerScore > humanScore) {
    return "You lose the game!"
  }

  else {
    return "It's a tie!"
  }
}