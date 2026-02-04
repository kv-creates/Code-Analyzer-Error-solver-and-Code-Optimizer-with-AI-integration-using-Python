# DSA Code Analyzer & Optimizer

A Python desktop application that analyzes Python code for errors, complexity, and optimization opportunities using Data Structures and Algorithms (DSA) concepts with AI-powered assistance.

## Features

- **Code Analysis**: Detect syntax errors, performance issues, and optimization opportunities
- **Complexity Detection**: Automatically identify Big-O complexity (O(1), O(n), O(n²), O(n³), O(n log n))
- **AI-Powered Fixes**: Use HuggingFace API to get intelligent error fixes
- **AI Optimization**: Get optimized code suggestions with complexity improvements
- **DSA Implementation**: Built using Stack, Queue, and LRU Cache data structures
- **User-Friendly GUI**: Clean Tkinter interface with split-pane design

## DSA Components

- **Stack**: Maintains error history
- **Queue**: Manages analysis task queue
- **LRU Cache**: Caches complexity analysis results for performance

## Screenshot

![DSA Code Analyzer](screenshot.png)

## Installation

### Prerequisites

- Python 3.7+
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/dsa-code-analyzer.git
cd dsa-code-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python dsa.py
```

## Usage

### Basic Analysis

1. Enter or paste Python code in the left panel
2. Click **Analyze** to check for errors and complexity
3. View results in the right panel

### AI-Powered Features

1. Get a HuggingFace API token from [HuggingFace](https://huggingface.co/settings/tokens)
2. Enter the token in the "HF Token" field
3. Click **Set** to configure the API
4. Use **AI Fix** to get error corrections
5. Use **AI Optimize** to get optimization suggestions

## Code Analysis Features

### Error Detection

- Syntax errors
- Using reserved keywords as variable names
- Performance warnings (nested loops, list operations)
- Optimization suggestions (set vs list for membership testing)

### Complexity Analysis

Automatically detects:
- O(1) - Constant time
- O(n) - Linear time
- O(n log n) - Linearithmic time
- O(n²) - Quadratic time
- O(n³) - Cubic time

## Project Structure

```
dsa-code-analyzer/
│
├── dsa.py              # Main application file
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── LICENSE            # MIT License
└── .gitignore         # Git ignore file
```

## Technologies Used

- **Python 3.x**
- **Tkinter**: GUI framework
- **AST**: Python Abstract Syntax Tree for code parsing
- **OpenAI Library**: For HuggingFace API integration
- **Threading**: For non-blocking AI operations

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with core Data Structures and Algorithms concepts
- Uses HuggingFace's router API for AI capabilities
- Inspired by the need for better code analysis tools for learners

## Author

Your Name - [Your GitHub Profile](https://github.com/yourusername)

## Support

If you find this project helpful, please give it a ⭐ on GitHub!
