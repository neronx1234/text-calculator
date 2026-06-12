# TextCalc

Why settle for a predictable calculator when you can have one that keeps you on your toes? **TextCalc** is a Python-based calculator that adds a layer of uncertainty to your math, perfect for when you need an answer... but you're willing to gamble on the result.

---

## 🚀 The Core Concept
Most calculators give you one answer. TextCalc gives you options. By utilizing our proprietary **"or" logic**, you can input multiple expressions and let the program decide which result it feels like giving you today.

### Syntax
The calculator uses a simple command structure:
`[action] [number1] [operator] [number2]`

* **Deterministic:** `add 1 and 2` ➔ Always outputs `3`.
* **Chaotic:** `add 1 and 2 or 3` ➔ Outputs either `3` or `4` depending on your luck!

---

## 🛠 Features

| Feature | Description |
| :--- | :--- |
| **Arithmetic** | Supports Add, Subtract, Multiply, and Divide. |
| **Logic** | Use `and` for standard calculation. |
| **Luck-Based** | Use `or` to trigger randomized results. |

---

## 💻 Getting Started

### Prerequisites
* Python 3.11+ installed on your machine.

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/neronx1234/text-calculator.git
   ```
2. Navigate to the project directory:
   ```bash
   cd text-calculator
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

## Usage Examples

### Standard Operation

> add 10 and 5
Result: 15

### Chaotic Operation

> add 10 and 5 or 3
Result: Either 15 or 13 (randomly selected)

## Contributing

Found a bug, or want to make the calculator even less predictable? Contributions are welcome! Feel free to open an issue or submit a pull request.

Built with ❤️ and a dash of randomness.