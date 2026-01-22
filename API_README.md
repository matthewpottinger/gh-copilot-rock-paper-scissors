# Rock, Paper, Scissors, Lizard, Spock REST API

A Flask-based REST API for playing Rock, Paper, Scissors, Lizard, Spock.

## Installation

```bash
pip install flask pytest
```

## Running the API Server

```bash
python app.py
```

The server will start on `http://0.0.0.0:5000`

## API Endpoints

### 1. Play a Game
**POST** `/play/<choice>`

Make a choice and play against the computer.

**Valid choices:** `rock`, `paper`, `scissors`, `lizard`, `spock`

**Example:**
```bash
curl -X POST http://localhost:5000/play/rock
```

**Response:**
```json
{
  "user_choice": "rock",
  "computer_choice": "scissors",
  "outcome": "win",
  "message": "You win! Rock beats scissors",
  "stats": {
    "user_score": 1,
    "computer_score": 0,
    "ties": 0,
    "total_games": 1
  }
}
```

### 2. Get Statistics
**GET** `/stats`

Get current game statistics.

**Example:**
```bash
curl http://localhost:5000/stats
```

**Response:**
```json
{
  "user_score": 5,
  "computer_score": 3,
  "ties": 2,
  "total_games": 10
}
```

### 3. Reset Statistics
**POST** `/reset`

Reset all game statistics to zero.

**Example:**
```bash
curl -X POST http://localhost:5000/reset
```

### 4. Get Valid Choices
**GET** `/choices`

Get a list of valid choices and their endpoints.

**Example:**
```bash
curl http://localhost:5000/choices
```

### 5. API Documentation
**GET** `/`

Get API documentation and available endpoints.

**Example:**
```bash
curl http://localhost:5000/
```

## Game Rules

- Rock crushes Scissors and Lizard
- Paper covers Rock and disproves Spock
- Scissors cuts Paper and decapitates Lizard
- Lizard eats Paper and poisons Spock
- Spock smashes Scissors and vaporizes Rock

## Running Tests

Run the API tests:
```bash
pytest test_app.py -v
```

Run all tests (CLI + API):
```bash
pytest -v
```

## Example Usage

### Play multiple rounds
```bash
# Play with rock
curl -X POST http://localhost:5000/play/rock

# Play with paper
curl -X POST http://localhost:5000/play/paper

# Play with scissors
curl -X POST http://localhost:5000/play/scissors

# Play with lizard
curl -X POST http://localhost:5000/play/lizard

# Play with spock
curl -X POST http://localhost:5000/play/spock

# Check your stats
curl http://localhost:5000/stats

# Reset and start over
curl -X POST http://localhost:5000/reset
```

### Error Handling

Invalid choice returns 400 error:
```bash
curl -X POST http://localhost:5000/play/invalid
```

Response:
```json
{
  "error": "Invalid choice",
  "valid_choices": ["rock", "paper", "scissors", "lizard", "spock"]
}
```

## Features

- ✅ RESTful API design
- ✅ Persistent game statistics
- ✅ Case-insensitive input
- ✅ Comprehensive error handling
- ✅ Full test coverage
- ✅ JSON responses
