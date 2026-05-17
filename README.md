# Luanti Bot Swarm Manager & Patched Engines

An automated, lightweight bot swarm manager designed to spawn headless client sessions and stress test **Luanti (formerly Minetest)** servers. 

This repository contains:
1. **`bot_manager.py`**: A python script to orchestrate multiple concurrent bot sessions.
2. **`luanti-0.4.17`**: A customized 0.4.17 engine source, patched to handle zero-window/null-video-driver instances gracefully without crashing from division-by-zero errors.
3. **`luanti-5.4.0`**: A modern 5.4.0 engine source customized for compatibility.

---

## Features
* **Automated Life-Cycle Management**: Easily spawn, track, and shut down dozens of bot processes simultaneously.
* **Robust Headless Operations**: Patches in the engine prevent crashes when running with `video_driver = null` (where dimensions return 0 width/height).
* **Random Inputs**: Configured to simulate active players by sending randomized movements/inputs to the server.
* **Server Performance Profiling**: Ideal for benchmarking server limits, testing security filters, and checking gameplay performance under high concurrent player loads.

---

## Getting Started

### Prerequisites
* **Python 3.x** (for running the manager script)
* **CMake** & a C++ compilation toolchain (such as Visual Studio on Windows or GCC/Clang on Linux/macOS)

### Building the Patched Client

#### Windows (using CMake & Visual Studio)
1. Open PowerShell and navigate to the desired engine source (e.g., `luanti-0.4.17`):
   ```powershell
   cd luanti-0.4.17
   mkdir build
   cd build
   cmake .. -G "Visual Studio 17 2022" -A x64
   cmake --build . --config Release
   ```
2. The compiled binary (`chainsawfire.exe` or `minetest.exe`) along with its required dynamic link libraries (`.dll`s) will be generated in `bin/Release/`.

---

## Running the Bot Swarm

Use the `bot_manager.py` script to spin up the swarm. 

```bash
python bot_manager.py --exe luanti-0.4.17/bin/Release/chainsawfire.exe --address <SERVER_IP> --port <PORT> --count 5
```

### Script Arguments:
* `--exe`: Path to the compiled Luanti executable (defaults to `luanti-0.4.17/bin/Release/chainsawfire.exe`).
* `--address`: IP address of the target server (defaults to `127.0.0.1`).
* `--port`: Port number of the target server (defaults to `30000`).
* `--count`: Number of bots to spawn concurrently (defaults to `1`).
* `--prefix`: Prefix for the dynamically generated random names (defaults to `Bot_`).

---

## License & Credits
* Original Engine: Copyright (C) 2010-2026 Perttu Ahola <celeron55@gmail.com> and contributors. Licensed under LGPLv2.1+.
* Swarm Manager & Patches: Developed by **GP-commits**.
