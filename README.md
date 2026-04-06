# Tic Tac Toe Game 🎮

A modern, interactive Tic Tac Toe game with multiple versions: web-based and desktop applications.

## Features ✨

- **🌐 Web Version**: Browser-based game with beautiful UI
- **🖥️ Desktop App**: Native macOS application using Tkinter
- **🤖 AI Opponent**: Smart AI that plays strategically
- **👥 Two Game Modes**: 
  - Player vs Player
  - Player vs AI (with difficulty through smart AI logic)
- **📱 Responsive Design**: Works on all screen sizes
- **🎨 Modern UI**: Beautiful gradient design with smooth animations

## Installation & Usage

### Option 1: Standalone macOS App (Easiest)
Simply double-click `dist/Tic Tac Toe.app` and play!

### Option 2: Run from Terminal

**Web Version:**
```bash
python3 -m http.server 8000
# Then open http://localhost:8000 in your browser
```

**Desktop App:**
```bash
python3 app.py
```

**Launcher (Choose between Web or Desktop):**
```bash
python3 launcher.py
```

## Files

- `app.py` - Desktop application (Tkinter GUI)
- `launcher.py` - Unified launcher to choose between web or desktop
- `index.html` - Web version HTML
- `style.css` - Modern styling
- `script.js` - Web version game logic
- `build.sh` - Script to build macOS app

## Requirements

- Python 3.7+
- tkinter (usually included with Python)
- For building: PyInstaller

## Building Your Own macOS App

```bash
pip3 install pyinstaller
./build.sh
```

## How to Play

1. Choose your game mode (Player vs Player or Player vs AI)
2. Click on empty cells to make your move
3. First to get 3 in a row (horizontal, vertical, or diagonal) wins!
4. Click "Reset Game" to start a new game

## AI Strategy

The AI opponent uses a priority-based strategy:
1. Win if possible
2. Block player's winning move
3. Take center position (if available)
4. Take corner positions
5. Take any remaining position

## License

MIT License - Feel free to use and modify!

---

**Created with ❤️** - Enjoy the game! 🎉
