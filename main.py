import sys, os, subprocess
from scanner import run_scan

def scan(ip, port):
    open_ports = run_scan(ip, port)
    return open_ports

def sniffer_start(prot):
    global sniffer_process
    if 'sniffer_process' not in globals():
        sniffer_process = None
    if sniffer_process is None:
        command = f'start cmd /k sniffer {prot}'
        sniffer_process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            shell=True,
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )
        return "Sniffer started in a new console window"
    else:
        print("Sniffer is already running.")

def sniffer_stop():
    global sniffer_process
    if sniffer_process is not None:
        sniffer_process = None
        return "Sniffer detached (press CTRL+C in sniffer window to stop)"
    else:
        return "No sniffer running"

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("NetScan - Network Scanner and Sniffer")
        print("1. Scan Ports")
        print("2. Start Sniffing")
        print("3. Stop Sniffing")
        print("4. Exit")
        command = input("Choose an option: ")
        os.system('cls')

        if command == "1":
            print("Port Scanner")
            ip = input("Enter IP address: ")
            port_range = input("Enter port range: ")
            open_ports = scan(ip, port_range)
            if open_ports:
                print(f"Open ports: {', '.join(map(str, open_ports))}")
            else:
                print("No open ports found.")
            input("Press Enter to continue...")
            os.system('cls')
        elif command == "2":
            prot = input("Choose protocol(ICMP, TCP, UDP): ").lower()
            print(sniffer_start(prot))
        elif command == "3":
            print(sniffer_stop())
        elif command == "4":
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid command. Please try again.")

if __name__ == "__main__":
    main()