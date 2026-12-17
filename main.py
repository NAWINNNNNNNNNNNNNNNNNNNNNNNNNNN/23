import machine
import time

def main():
    run = True
    cause = machine.reset_cause()

    if cause == machine.SOFT_RESET:
        print("main() BOOT: soft reset -> drop to REPL")
        run = False
    elif cause == machine.DEEPSLEEP_RESET:
        print("main() BOOT: deep sleep reset")
    elif cause == machine.PWRON_RESET:
        print("main() BOOT: PWRON_RESET (waiting 5s...)")
        time.sleep(5)
    elif cause == machine.WDT_RESET:
        print("main() BOOT: WDT_RESET")
    else:
        print("main() BOOT: other reset cause:", cause)

    if run:
        try:
            import wifi
            wifi.connect()

            import app
            app.run()
        except Exception as e:
            print("Critical Error in main():", e)
            print("Rebooting in 10 seconds...")
            time.sleep(10)
            machine.reset()

    print("main(): drop to repl")

if __name__ == "__main__":
    main()
