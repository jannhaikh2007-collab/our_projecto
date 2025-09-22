<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Bytes & Bites Cooking Quiz Game</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Baloo+2&display=swap');
  body {
    margin: 0; padding: 0;
    font-family: 'Baloo 2', cursive;
    background: url('https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=1350&q=80') no-repeat center center fixed;
    background-size: cover;
    color: #4e342e;
    user-select: none;
  }
  #game, #main-menu {
    max-width: 700px;
    margin: 40px auto;
    background: rgba(255, 243, 224, 0.9);
    padding: 25px 30px;
    border-radius: 15px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    text-align: center;
  }
  #main-menu {
    display: block;
  }
  h2 {
    font-size: 2.8rem;
    margin-bottom: 20px;
    color: #bf360c;
    text-shadow: 1px 1px 4px #fff3e0;
  }
  button {
    cursor: pointer;
    user-select: none;
  }
  .menu-btn {
    background: linear-gradient(145deg, #ffcc80, #ffb74d);
    border: 2px solid #f57c00;
    border-radius: 14px;
    box-shadow: 0 5px 15px rgba(245, 124, 0, 0.7);
    padding: 16px 60px;
    font-size: 1.5rem;
    font-weight: 800;
    color: #4e342e;
    margin: 15px;
    transition: background-color 0.3s ease, transform 0.15s ease;
    display: inline-block;
  }
  .menu-btn:hover {
    background: #ff9800;
    color: white;
    transform: scale(1.05);
  }
  #score {
    font-weight: 700;
    font-size: 1.3rem;
    margin-bottom: 15px;
    color: #d84315;
  }
  #difficulty-label {
    font-weight: 700;
    font-size: 1.2rem;
    margin-bottom: 10px;
    color: #6d4c41;
  }
  #order-card {
    background: #fff8e1;
    border: 3px solid #ffa726;
    border-radius: 12px;
    padding: 15px 20px;
    margin-bottom: 25px;
    box-shadow: 0 3px 8px rgba(255, 152, 0, 0.4);
    font-size: 1.2rem;
    font-weight: 700;
    display: inline-block;
    min-width: 280px;
  }
  #ingredients {
    margin-bottom: 25px;
  }
  .ingredient-btn {
    display: inline-block;
    background: linear-gradient(145deg, #ffcc80, #ffb74d);
    border: 2px solid #f57c00;
    border-radius: 10px;
    box-shadow: 0 5px 10px rgba(245, 124, 0, 0.3);
    padding: 12px 22px;
    margin: 8px 10px;
    font-weight: 700;
    font-size: 1.1rem;
    color: #4e342e;
    cursor: pointer;
    transition: transform 0.15s ease, box-shadow 0.3s ease;
    position: relative;
    user-select: none;
  }
  .ingredient-btn:hover {
    transform: scale(1.1);
    box-shadow: 0 8px 16px rgba(245, 124, 0, 0.5);
  }
  .ingredient-btn:active {
    transform: scale(0.95);
  }
  .ingredient-btn.clicked {
    animation: bounce 0.3s ease forwards;
  }
  @keyframes bounce {
    0% { transform: scale(1); }
    50% { transform: scale(1.2); }
    100% { transform: scale(1); }
  }
  #assembled {
    min-height: 50px;
    background: #fff3e0;
    border: 2px dashed #ffa726;
    border-radius: 12px;
    padding: 15px;
    font-size: 1.1rem;
    font-weight: 700;
    color: #bf360c;
    margin-bottom: 25px;
    min-width: 320px;
    display: inline-block;
  }
  #serve-btn {
    background: #ef6c00;
    border: none;
    border-radius: 14px;
    padding: 14px 40px;
    font-size: 1.3rem;
    color: white;
    font-weight: 800;
    box-shadow: 0 5px 15px rgba(239, 108, 0, 0.7);
    cursor: pointer;
    transition: background-color 0.3s ease;
    margin-right: 20px;
  }
  #serve-btn:hover {
    background: #ff9800;
  }
  #quit-btn {
    background: #d32f2f;
    border: none;
    border-radius: 14px;
    padding: 14px 40px;
    font-size: 1.3rem;
    color: white;
    font-weight: 800;
    box-shadow: 0 5px 15px rgba(211, 47, 47, 0.7);
    cursor: pointer;
    transition: background-color 0.3s ease;
  }
  #quit-btn:hover {
    background: #ef5350;
  }
  #status {
    margin-top: 20px;
    font-size: 1.2rem;
    font-weight: 700;
    min-height: 32px;
    transition: background-color 0.5s ease;
    border-radius: 10px;
  }
  #status.correct {
    background-color: #a5d6a7;
    color: #1b5e20;
  }
  #status.wrong {
    background-color: #ef9a9a;
    color: #b71c1c;
  }
  #timer-container {
    margin-top: 30px;
    width: 320px;
    background: #ffe0b2;
    border-radius: 20px;
    overflow: hidden;
    margin-left: auto;
    margin-right: auto;
    box-shadow: inset 0 0 8px #f57c00;
  }
  #timer-bar {
    height: 24px;
    background: #ff6f00;
    width: 100%;
    transition: width 1s linear;
  }
  #footer {
    margin-top: 40px;
    font-size: 0.85rem;
    color: #6d4c41;
    font-style: italic;
  }
  #quiz-modal {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(0,0,0,0.6);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 9999;
    font-family: 'Baloo 2', cursive;
  }
  #quiz-content {
    background: #fff8e1;
    border-radius: 15px;
    padding: 25px 30px;
    max-width: 600px;
    box-shadow: 0 5px 25px rgba(0,0,0,0.4);
    text-align: left;
  }
  #quiz-content h3 {
    color: #bf360c;
    margin-bottom: 15px;
  }
  .quiz-answer {
    display: block;
    background: #ffcc80;
    border: 2px solid #f57c00;
    border-radius: 12px;
    padding: 12px 20px;
    margin: 10px 0;
    cursor: pointer;
    font-weight: 700;
    color: #4e342e;
    transition: background-color 0.25s ease;
    user-select: none;
  }
  .quiz-answer:hover {
    background: #ffa726;
  }
  .quiz-answer:active {
    background: #ffb74d;
  }
  #quiz-feedback {
    margin-top: 15px;
    font-weight: 700;
    font-size: 1.1rem;
    min-height: 28px;
  }
</style>
</head>
<body>

<!-- MAIN MENU -->
<div id="main-menu">
  <h2>Bytes & Bites</h2>
  <button id="start-btn" class="menu-btn">Start Game 🍳</button>
</div>

<!-- GAMEPLAY -->
<div id="game" style="display:none;">
  <div id="score">Score: 0</div>
  <div id="difficulty-label">Difficulty: Easy</div>
  <div id="order-card">Order: <span id="current-order"></span></div>
  
  <div id="ingredients">
    <button class="ingredient-btn" data-ingredient="bun">🍔 Bun</button>
    <button class="ingredient-btn" data-ingredient="lettuce">🥬 Lettuce</button>
    <button class="ingredient-btn" data-ingredient="patty">🍖 Patty</button>
    <button class="ingredient-btn" data-ingredient="cheese">🧀 Cheese</button>
    <button class="ingredient-btn" data-ingredient="tomato">🍅 Tomato</button>
  </div>
  
  <div>
    Assembled: <div id="assembled"></div>
  </div>
  
  <button id="serve-btn">Serve 🍽️</button>
  <button id="quit-btn">Quit to Menu ❌</button>
  
  <div id="status"></div>
  
  <div id="timer-container">
    <div id="timer-bar"></div>
  </div>
  
  <div id="footer">Click ingredients in order, then press Serve!</div>
</div>

<!-- QUIZ MODAL -->
<div id="quiz-modal" style="display:none;">
  <div id="quiz-content">
    <h3 id="quiz-question">Question?</h3>
    <div id="quiz-answers"></div>
    <div id="quiz-feedback"></div>
  </div>
</div>

<script>
  // Data

  const difficultyLevels = ['easy', 'medium', 'hard'];

  const ordersByDifficulty = {
    easy: [
      ['bun', 'patty', 'bun'],
      ['bun', 'lettuce', 'patty', 'bun'],
      ['bun', 'patty', 'cheese', 'tomato', 'bun'],
      ['bun', 'cheese', 'patty', 'bun'],
      ['bun', 'tomato', 'lettuce', 'bun'],
      ['bun', 'patty', 'lettuce', 'cheese', 'bun']
    ],
    medium: [
      ['bun', 'patty', 'cheese', 'lettuce', 'tomato', 'bun'],
      ['bun', 'patty', 'patty', 'cheese', 'bun'],
      ['bun', 'lettuce', 'lettuce', 'patty', 'cheese', 'bun'],
      ['bun', 'cheese', 'lettuce', 'patty', 'tomato', 'bun'],
      ['bun', 'patty', 'tomato', 'tomato', 'cheese', 'bun'],
      ['bun', 'lettuce', 'patty', 'cheese', 'lettuce', 'bun']
    ],
    hard: [
      ['bun', 'patty', 'cheese', 'tomato', 'lettuce', 'patty', 'bun'],
      ['bun', 'cheese', 'patty', 'lettuce', 'cheese', 'tomato', 'bun'],
      ['bun', 'lettuce', 'patty', 'lettuce', 'cheese', 'tomato', 'patty', 'bun'],
      ['bun', 'patty', 'patty', 'lettuce', 'cheese', 'tomato', 'bun'],
      ['bun', 'cheese', 'lettuce', 'patty', 'patty', 'tomato', 'bun'],
      ['bun', 'lettuce', 'cheese', 'tomato', 'patty', 'cheese', 'bun']
    ]
  };

  const ingredientNames = {
    bun: "🍔 Bun",
    lettuce: "🥬 Lettuce",
    patty: "🍖 Patty",
    cheese: "🧀 Cheese",
    tomato: "🍅 Tomato"
  };

  const quizQuestionsByDifficulty = {
    easy: [
      {
        question: "What temperature should you cook ground beef to be safe?",
        answers: [
          { text: "145°F (63°C)", correct: false },
          { text: "160°F (71°C)", correct: true },
          { text: "180°F (82°C)", correct: false },
        ],
      },
      {
        question: "Which ingredient is NOT typically used in a burger?",
        answers: [
          { text: "Lettuce", correct: false },
          { text: "Cheese", correct: false },
          { text: "Chocolate", correct: true },
        ],
      },
      {
        question: "Which vegetable is red and juicy, often sliced for burgers?",
        answers: [
          { text: "Tomato", correct: true },
          { text: "Lettuce", correct: false },
          { text: "Onion", correct: false },
        ],
      },
      {
        question: "What kitchen tool is used to flip pancakes?",
        answers: [
          { text: "Spatula", correct: true },
          { text: "Whisk", correct: false },
          { text: "Tongs", correct: false },
        ],
      },
      {
        question: "Which of these is NOT a type of cooking method?",
        answers: [
          { text: "Boiling", correct: false },
          { text: "Baking", correct: false },
          { text: "Filing", correct: true },
        ],
      },
      {
        question: "How should you thaw frozen meat safely?",
        answers: [
          { text: "Leave it on the counter", correct: false },
          { text: "In the refrigerator", correct: true },
          { text: "In hot water", correct: false },
        ],
      }
    ],
    medium: [
      {
        question: "Which spice is known as the 'queen of spices'?",
        answers: [
          { text: "Black Pepper", correct: true },
          { text: "Cinnamon", correct: false },
          { text: "Nutmeg", correct: false },
        ],
      },
      {
        question: "Which ingredient helps bread to rise?",
        answers: [
          { text: "Salt", correct: false },
          { text: "Yeast", correct: true },
          { text: "Sugar", correct: false },
        ],
      },
      {
        question: "What is the main ingredient in guacamole?",
        answers: [
          { text: "Tomato", correct: false },
          { text: "Avocado", correct: true },
          { text: "Onion", correct: false },
        ],
      },
      {
        question: "Which of these is a safe way to prevent cross-contamination?",
        answers: [
          { text: "Use separate cutting boards for meat and vegetables", correct: true },
          { text: "Wash hands after handling raw meat", correct: true },
          { text: "Use the same knife for raw chicken and salad without washing", correct: false },
        ],
      },
      {
        question: "Which kitchen tool is used for grating cheese?",
        answers: [
          { text: "Grater", correct: true },
          { text: "Peeler", correct: false },
          { text: "Sieve", correct: false },
        ],
      },
      {
        question: "Which fruit is traditionally used in a 'Banana Split' dessert?",
        answers: [
          { text: "Banana", correct: true },
          { text: "Apple", correct: false },
          { text: "Pear", correct: false },
        ],
      }
    ],
    hard: [
      {
        question: "What is the name of the process of cooking food slowly in liquid at low temperature?",
        answers: [
          { text: "Boiling", correct: false },
          { text: "Simmering", correct: true },
          { text: "Frying", correct: false },
        ],
      },
      {
        question: "Which nutrient is most abundant in eggs?",
        answers: [
          { text: "Carbohydrates", correct: false },
          { text: "Proteins", correct: true },
          { text: "Fats", correct: false },
        ],
      },
      {
        question: "What does 'al dente' mean when cooking pasta?",
        answers: [
          { text: "Overcooked", correct: false },
          { text: "Firm to the bite", correct: true },
          { text: "Soft and mushy", correct: false },
        ],
      },
      {
        question: "Which of these is a common allergen in food?",
        answers: [
          { text: "Gluten", correct: true },
          { text: "Salt", correct: false },
          { text: "Pepper", correct: false },
        ],
      },
      {
        question: "What tool is used to measure the internal temperature of cooked meat?",
        answers: [
          { text: "Meat thermometer", correct: true },
          { text: "Timer", correct: false },
          { text: "Scale", correct: false },
        ],
      },
      {
        question: "What type of cooking uses dry heat without oil?",
        answers: [
          { text: "Steaming", correct: false },
          { text: "Baking", correct: true },
          { text: "Boiling", correct: false },
        ],
      }
    ]
  };

  // Game State
  let score = 0;
  let currentDifficultyIndex = 0;
  let currentDifficulty = difficultyLevels[currentDifficultyIndex];
  let currentOrder = [];
  let assembledOrder = [];
  let timer = 30;
  let timerInterval = null;
  let quizQuestionsUsed = [];
  let currentQuizIndex = -1;

  // DOM Elements
  const mainMenu = document.getElementById('main-menu');
  const gameDiv = document.getElementById('game');
  const scoreElem = document.getElementById('score');
  const difficultyLabel = document.getElementById('difficulty-label');
  const orderElem = document.getElementById('current-order');
  const assembledElem = document.getElementById('assembled');
  const ingredientButtons = document.querySelectorAll('.ingredient-btn');
  const serveBtn = document.getElementById('serve-btn');
  const quitBtn = document.getElementById('quit-btn');
  const statusElem = document.getElementById('status');
  const timerBar = document.getElementById('timer-bar');
  const startBtn = document.getElementById('start-btn');
  const quizModal = document.getElementById('quiz-modal');
  const quizQuestionElem = document.getElementById('quiz-question');
  const quizAnswersElem = document.getElementById('quiz-answers');
  const quizFeedbackElem = document.getElementById('quiz-feedback');

  // SOUNDS (using free sources, small sounds embedded as base64)
  const sounds = {
    click: new Audio('data:audio/wav;base64,UklGRhQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQA...'), // short click sound (placeholder, replace below)
    correctOrder: new Audio('data:audio/wav;base64,UklGRlIAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAA=='), // short success beep (placeholder)
    wrongOrder: new Audio('data:audio/wav;base64,UklGRlIAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAA=='), // short fail beep (placeholder)
    quizCorrect: new Audio('data:audio/wav;base64,UklGRlIAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAA=='), // short success beep (placeholder)
    quizWrong: new Audio('data:audio/wav;base64,UklGRlIAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAA==') // short fail beep (placeholder)
  };

  // For the sake of brevity, I'm using simple placeholders for sounds.
  // You can replace the data URLs above with real small audio clips or host your own.

  // Helper to play sound safely
  function playSound(sound) {
    if (!sound) return;
    sound.currentTime = 0;
    sound.play().catch(() => {});
  }

  // Utility
  function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
  }

  // Show main menu
  function showMenu() {
    gameDiv.style.display = 'none';
    quizModal.style.display = 'none';
    mainMenu.style.display = 'block';
  }

  // Start game setup
  function startGame() {
    mainMenu.style.display = 'none';
    gameDiv.style.display = 'block';
    quizModal.style.display = 'none';
    score = 0;
    currentDifficultyIndex = 0;
    currentDifficulty = difficultyLevels[currentDifficultyIndex];
    quizQuestionsUsed = [];
    currentQuizIndex = 0;
    updateScore();
    updateDifficultyLabel();
    startNewOrder();
  }

  // Update difficulty label
  function updateDifficultyLabel() {
    difficultyLabel.textContent = `Difficulty: ${capitalize(currentDifficulty)}`;
  }

  // Update score display
  function updateScore() {
    scoreElem.textContent = `Score: ${score}`;
  }

  // Pick random order for current difficulty
  function getRandomOrder() {
    const orders = ordersByDifficulty[currentDifficulty];
    return orders[Math.floor(Math.random() * orders.length)];
  }

  // Show order ingredients text (for player info)
  function showOrder() {
    orderElem.textContent = currentOrder.map(i => ingredientNames[i]).join(', ');
  }

  // Clear assembled order display
  function clearAssembled() {
    assembledOrder = [];
    assembledElem.textContent = '';
  }

  // Animate status background color flash
  function flashStatus(success) {
    statusElem.classList.add(success ? 'correct' : 'wrong');
    setTimeout(() => {
      statusElem.classList.remove(success ? 'correct' : 'wrong');
    }, 1000);
  }

  // Add ingredient clicked
  ingredientButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      playSound(sounds.click);
      assembledOrder.push(btn.getAttribute('data-ingredient'));
      assembledElem.textContent = assembledOrder.map(i => ingredientNames[i]).join(' + ');
      // Add bounce animation
      btn.classList.add('clicked');
      setTimeout(() => {
        btn.classList.remove('clicked');
      }, 300);
    });
  });

  // Start timer
  function startTimer() {
    timer = 30;
    timerBar.style.width = '100%';
    timerInterval = setInterval(() => {
      timer--;
      timerBar.style.width = `${(timer / 30) * 100}%`;
      if(timer <= 0) {
        clearInterval(timerInterval);
        statusElem.textContent = 'Time is up! Order failed.';
        playSound(sounds.wrongOrder);
        flashStatus(false);
        setTimeout(() => {
          startNewOrder();
        }, 2000);
      }
    }, 1000);
  }

  // Stop timer
  function stopTimer() {
    clearInterval(timerInterval);
  }

  // Check if assembled order matches current order
  function checkOrder() {
    if(assembledOrder.length !== currentOrder.length) return false;
    for(let i = 0; i < currentOrder.length; i++) {
      if(assembledOrder[i] !== currentOrder[i]) return false;
    }
    return true;
  }

  // Start new order
  function startNewOrder() {
    stopTimer();
    clearAssembled();
    statusElem.textContent = '';
    currentOrder = getRandomOrder();
    showOrder();
    startTimer();
  }

  // Quiz handling
  function loadQuiz() {
    quizModal.style.display = 'flex';
    quizFeedbackElem.textContent = '';
    const questions = quizQuestionsByDifficulty[currentDifficulty];
    // Avoid repeat questions until all used
    if(quizQuestionsUsed.length === questions.length) {
      quizQuestionsUsed = [];
    }
    // Pick a random question index not used yet
    let availableIndexes = [];
    for(let i=0; i<questions.length; i++) {
      if(!quizQuestionsUsed.includes(i)) availableIndexes.push(i);
    }
    currentQuizIndex = availableIndexes[Math.floor(Math.random() * availableIndexes.length)];
    quizQuestionsUsed.push(currentQuizIndex);
    const q = questions[currentQuizIndex];
    quizQuestionElem.textContent = q.question;
    quizAnswersElem.innerHTML = '';
    q.answers.forEach((ans, idx) => {
      const ansBtn = document.createElement('button');
      ansBtn.classList.add('quiz-answer');
      ansBtn.textContent = ans.text;
      ansBtn.addEventListener('click', () => {
        if(ans.correct) {
          quizFeedbackElem.textContent = '✅ Correct!';
          playSound(sounds.quizCorrect);
          score++;
          updateScore();
          flashStatus(true);
          // Difficulty up every 3 points
          if(score > 0 && score % 3 === 0 && currentDifficultyIndex < difficultyLevels.length - 1) {
            currentDifficultyIndex++;
            currentDifficulty = difficultyLevels[currentDifficultyIndex];
            updateDifficultyLabel();
          }
          setTimeout(() => {
            quizModal.style.display = 'none';
            startNewOrder();
          }, 1500);
        } else {
          quizFeedbackElem.textContent = '❌ Wrong. Try again!';
          playSound(sounds.quizWrong);
          flashStatus(false);
        }
      });
      quizAnswersElem.appendChild(ansBtn);
    });
  }

  // Serve order handler
  serveBtn.addEventListener('click', () => {
    stopTimer();
    if(checkOrder()) {
      statusElem.textContent = "Order correct! Now answer this question:";
      playSound(sounds.correctOrder);
      flashStatus(true);
      setTimeout(() => {
        loadQuiz();
      }, 1200);
    } else {
      statusElem.textContent = "Order incorrect. Try again.";
      playSound(sounds.wrongOrder);
      flashStatus(false);
      startTimer();
    }
  });

  // Quit button handler
  quitBtn.addEventListener('click', () => {
    stopTimer();
    showMenu();
  });

  // Start button handler
  startBtn.addEventListener('click', () => {
    startGame();
  });

  // Initial display
  showMenu();

</script>

</body>
</html>

