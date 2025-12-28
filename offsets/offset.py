# 

import os
import subprocess


def execute_offset(record):
    ipaddress = record.machine.ipaddress

    taper_top_system = record.process.top_system_no
    taper_bottom_system = record.process.bottom_system_no
    deviate_system = record.process.deviate_system_no
    taper_top_macro = record.process.top_macro
    taper_bottom_macro = record.process.bottom_macro
    deviate_macro = record.process.deviate_macro

    # sidel_macro = record.process.side_l_macro
    # sidelr_macro = record.process.side_r_macro
    # system_no_sidel = record.process.system_no_side_l
    # system_no_sider = record.process.system_no_side_r

    stop_machine_flag = record.stop_machine

    if stop_machine_flag:
        result = stop_machine(ipaddress=ipaddress, system_no=record.machine.stop_system_no,
                              address_type=record.machine.stop_address_type, address_no=record.machine.stop_address_no)
        if result != 0:
            return result

    result = write_macro_offset(ipaddress=ipaddress, system_no=taper_top_system, macro_no=taper_top_macro, input_value=record.top_offset)
    if result != 0:
        return result
    result = write_macro_offset(ipaddress=ipaddress, system_no=taper_bottom_system, macro_no=taper_bottom_macro, input_value=record.bottom_offset)
    if result != 0:
        return result
    result = write_macro_offset(ipaddress=ipaddress, system_no=deviate_system, macro_no=deviate_macro, input_value=record.deviate_offset)
    if result != 0:
        return result

    # ยกเลิกส่วนที่เกี่ยวกับ side_l และ side_r
    # result = write_macro_offset(ipaddress=ipaddress, system_no=system_no_sidel, macro_no=sidel_macro, input_value=record.angle_l_offset)
    # if result != 0:
    #     return result
    # result = write_macro_offset(ipaddress=ipaddress, system_no=system_no_sider, macro_no=sidelr_macro, input_value=record.angle_r_offset)
    # if result != 0:
    #     return result

    return 0


def write_macro_offset(ipaddress, system_no, macro_no, input_value):
    decimal_digits, number_without_decimal = format_number(input_value)

    str_argument = "IP_" + ipaddress + ",SystemNo_" + str(system_no) + ",MacroNo_" + str(macro_no) + ",MacroVal_" + \
                   str(number_without_decimal) + ",DecimalVal_" + str(decimal_digits)
    if not os.path.exists('java/writeMacro.sh'):
        return -1
    result_code = subprocess.run(["cd java && ./writeMacro.sh " + str_argument], shell=True).returncode
    return result_code


def stop_machine(ipaddress, system_no, address_type, address_no):
    str_argument = "IP_" + ipaddress + ",SystemNo_" + str(system_no) + ",AddressType_" + str(address_type) + ",Address_" + str(address_no)
    if not os.path.exists('java/writeAddress.sh'):
        return -1
    result_code = subprocess.run(["cd java && ./writeAddress.sh " + str_argument], shell=True).returncode
    return result_code


def format_number(number):
    if not isinstance(number, (int, float)):
        raise ValueError('Invalid number')

    decimal_digits = len(str(number).split('.')[1]) if '.' in str(number) else 0
    number_without_decimal = int(number * (10 ** decimal_digits)) if decimal_digits > 0 else int(number)
    return decimal_digits, number_without_decimal


def convert_to_offset_value(digit, number):
    if digit < 1:
        raise ValueError("The number of digits must be greater than equal to 1")

    result = int(number * 10**digit)
    return result
