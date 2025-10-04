Fixing USB permission issues for the CAN adapter

If you see an error like:

	usb.core.USBError: [Errno 13] Access denied (insufficient permissions)

it's because your user doesn't have permission to open the USB device. The CAN adapter on this machine shows up as vendor:product 1d50:606f.

Create a udev rule to grant access for that device. Save the following to `/etc/udev/rules.d/99-can-adapter.rules` (requires sudo):

	# Grant access to Geschwister Schneider CAN adapter (1d50:606f)
	SUBSYSTEM=="usb", ATTR{idVendor}=="1d50", ATTR{idProduct}=="606f", MODE="0666", GROUP="plugdev"

Then reload udev rules and replug the device:

```bash
sudo udevadm control --reload-rules
sudo udevadm trigger
# or physically unplug/replug the USB adapter
```

Verify the device node permissions with `lsusb` and by checking access from Python:

```bash
lsusb | grep 1d50:606f
python3 -c "import usb; print(list(usb.core.find(find_all=True)))"
```

If your distro doesn't have a `plugdev` group, you can omit GROUP or use a group that exists on your system. As a temporary workaround only, run the script with sudo to verify it works:

```bash
sudo python3 main.py
```

Security note: setting MODE to 0666 makes the device readable/writable by all users. Prefer setting a group (e.g. plugdev) and adding trusted users to that group.

