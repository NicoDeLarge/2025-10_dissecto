import can
import usb
import sys
import time


def main():
    try:
        dev = usb.core.find(idVendor=0x1D50, idProduct=0x606F)

        bus = can.Bus(interface="gs_usb", channel=dev.product, index=0, bitrate=250000)

        print(bus.state)
        print(bus.protocol)

        print("Starting to send a message every 200ms for 2s")

        msg = can.Message(
            arbitration_id=0x123, data=[1, 2, 3, 4, 5, 6], is_extended_id=False
        )

        task = bus.send_periodic(msg, 1)

        assert isinstance(task, can.CyclicSendTaskABC)

        time.sleep(3)

        task.stop()
        print("stopped cyclic send")
        # bus.flush_tx_buffer()
        print(bus.state)

        # for x in range(3):
        #     time.sleep(1)
        #     print(f"sending message {x}")
        #     bus.send(msg)

        bus.shutdown()

    except usb.core.USBError as e:
        # Provide a helpful, actionable error message when permissions are insufficient.
        sys.stderr.write(
            "USBError: access denied (insufficient permissions) when opening USB device.\n"
        )
        sys.stderr.write("Possible fixes:\n")
        sys.stderr.write(
            " - Create a udev rule to grant access to the USB CAN adapter (see README.md).\n"
        )
        sys.stderr.write(
            " - Run the script as root (not recommended): sudo python3 main.py\n"
        )
        sys.stderr.write(f"Original error: {e}\n")
        return 1
    except Exception as e:
        sys.stderr.write(f"Unexpected error: {e}\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
