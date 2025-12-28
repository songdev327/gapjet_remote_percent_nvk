import os
import subprocess


def can_machine_input_state(ipaddress, system_no, address_type, address_no):
    argument_str = "IP_" + str(ipaddress) + ",SystemNo_" + str(system_no) + ",AddressType_" + \
                   str(address_type) + ",Address_" + str(address_no)

    if not os.path.exists('java/readAddress.sh'):
        return False

    result_code = subprocess.run(["cd java && ./readAddress.sh " + argument_str], shell=True).returncode
    print("result:" + str(result_code))
    if result_code == 0:
        return True
    elif result_code == 1:
        return False
    else:
        return False

