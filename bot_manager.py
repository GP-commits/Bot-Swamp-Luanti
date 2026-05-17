import subprocess
import time
import random
import string
import argparse
import sys
import os

def generate_random_name(length=4):
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    return f"Bot_{suffix}"

def start_bot(executable, address, port, name, password=""):
    # Create a temporary config file for headless mode if it doesn't exist
    conf_path = "bot.conf"
    if not os.path.exists(conf_path):
        with open(conf_path, "w") as f:
            f.write("video_driver = null\n")
            f.write("enable_sound = false\n")
            f.write("double_tap_jump_threshold = 0.2\n")
            f.write("fps_max = 60\n")
            f.write("pause_fps_max = 60\n")
            f.write("screenW = 800\n")
            f.write("screenH = 600\n")
            f.write("enable_shaders = false\n")
            f.write("enable_particles = false\n")
            f.write("show_hud = false\n")
            f.write("show_chat = false\n")

    cmd = [
        executable,
        "--address", address,
        "--port", str(port),
        "--name", name,
        "--password", password,
        "--go",
        "--random-input",
        "--config", conf_path
    ]
    
    print(f"[*] Starting bot: {name} (Connecting to {address}:{port})")
    # Using subprocess.DEVNULL to keep it truly headless and quiet
    return subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    parser = argparse.ArgumentParser(description="Luanti 0.4.17 Bot Manager")
    parser.add_argument("--exe", default="luanti-0.4.17/bin/Release/chainsawfire.exe", help="Path to minetest executable")
    parser.add_argument("--address", default="127.0.0.1", help="Server address")
    parser.add_argument("--port", type=int, default=30000, help="Server port")
    parser.add_argument("--count", type=int, default=1, help="Number of bots to spawn")
    parser.add_argument("--prefix", default="Bot_", help="Bot name prefix")
    
    args = parser.parse_args()

    # Fallback to minetest.exe if chainsawfire.exe not found
    if not os.path.exists(args.exe):
        alt_exe = args.exe.replace("chainsawfire.exe", "minetest.exe")
        if os.path.exists(alt_exe):
            args.exe = alt_exe
        else:
            # Try one more path from current directory
            local_exe = "luanti-0.4.17/bin/Release/chainsawfire.exe"
            if os.path.exists(local_exe):
                args.exe = local_exe
            else:
                print(f"[!] Error: Executable not found at {args.exe}")
                sys.exit(1)

    print(f"[*] Using executable: {args.exe}")
    print(f"[*] Starting {args.count} bots (Connecting to {args.address}:{args.port})")

    bots = []
    try:
        for i in range(args.count):
            name = generate_random_name()
            p = start_bot(args.exe, args.address, args.port, name)
            bots.append(p)
            # Add a small delay between joins to avoid overloading the server/auth
            time.sleep(0.5)

        print(f"[+] Successfully spawned {len(bots)} bots.")
        print("[*] Press Ctrl+C to stop all bots.")
        
        while True:
            # Keep the script running and check if processes are still alive
            for p in bots:
                if p.poll() is not None:
                    print(f"[!] A bot process exited (PID: {p.pid})")
                    bots.remove(p)
            
            if not bots:
                print("[!] All bots have stopped.")
                break
            
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n[*] Stopping all bots...")
        for p in bots:
            p.terminate()
        print("[+] Done.")

if __name__ == "__main__":
    main()
