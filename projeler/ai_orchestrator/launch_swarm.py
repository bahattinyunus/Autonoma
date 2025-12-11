
import subprocess
import time
import sys

DRONE_COUNT = 5 # Start 5 drones

def launch():
    print(f"🚀 Launching SWARM Protocol ({DRONE_COUNT} Units)...")
    processes = []
    
    for i in range(DRONE_COUNT):
        p = subprocess.Popen([sys.executable, "projeler/ai_orchestrator/drone.py"])
        processes.append(p)
        print(f"   [+] Drone-{i+1} Activated.")
        time.sleep(0.5)
        
    print("✅ SWARM OPERATIONAL. Press Ctrl+C to terminate all drones.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Terminating Swarm...")
        for p in processes:
            p.terminate()

if __name__ == "__main__":
    launch()
