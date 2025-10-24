import ipaddress
from subnetcalc import Ip

def get_ip_class_and_flags(ip_str):
    iface = ipaddress.ip_interface(ip_str)
    ip = iface.ip
    first = ip.packed[0]

    if ip.is_loopback:
        cls = "Loopback (127.x.x.x)"
    elif ip.is_unspecified:
        cls = "Unspecified (0.0.0.0)"
    elif 1 <= first <= 126:
        cls = "A"
    elif 128 <= first <= 191:
        cls = "B"
    elif 192 <= first <= 223:
        cls = "C"
    elif 224 <= first <= 239:
        cls = "D (Multicast)"
    elif 240 <= first <= 254:
        cls = "E (Experimental/Reserved)"
    elif first == 255:
        cls = "Broadcast (255.x.x.x)"
    else:
        cls = "Unknown"

    flags = []
    if ip.is_private:
        flags.append("private")
    if ip.is_multicast:
        flags.append("multicast")
    if ip.is_loopback:
        flags.append("loopback")
    if ip.is_reserved:
        flags.append("reserved")
    if ip.is_unspecified:
        flags.append("unspecified")

    return cls, flags

def prompt_ip():
    while True:
        try:
            user = input("Please enter an IP address with CIDR notation (e.g., 10.0.0.1/24): ").strip()
            if not user:
                print("Input cannot be empty. Please try again.")
                continue

            # Validate the IP address format
            ipaddress.ip_interface(user)

            # If your Ip constructor raises an error, catch them separately
            try:
                my_ip = Ip(user)
            except Exception as e:
                print(f"Error creating IP object: {e}")
                continue

            print(my_ip)

            cls, flags = get_ip_class_and_flags(user)
            print(f"Class: {cls}")
            if flags:
                print("Flags:", ", ".join(flags))
            break

        except ValueError:
            print("Invalid IP/CIDR format. Example valid input: 192.168.1.1/24")
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            break

if __name__ == "__main__":
    prompt_ip()