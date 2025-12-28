import os
import subprocess
import datetime


CONNECT_ERROR = "Connect Error"
EXECUTE_ERROR = "Execute Error"
ARGUMENT_ERROR = "Argument Error"
WRITE_ERROR = "Write Error"
READ_FILE_ERROR = "Read File Error"


def run_java_readMacro_file(ipaddress, system_no, macro_no):
    if not os.path.exists('java/readMacro.sh'):
        return EXECUTE_ERROR
    now = datetime.datetime.now()
    formatted_date = now.strftime("%Y%m%d%H%M%S")
    file_name = ipaddress+"-"+formatted_date+".txt"

    result_code = subprocess.run(
        ["cd java && ./readMacro.sh " + "IP_"+ipaddress+",systemNo_"+str(system_no)+",MacroNo_" + str(macro_no)+",File_" + file_name],
        shell=True).returncode

    if result_code == 0:  # result_code == 0 is success
        file_path = 'java/data/'+file_name
        read_value = ""
        try:
            with open(file_path, "r") as file:
                 read_value = file.read()
        except FileNotFoundError:
            read_value = READ_FILE_ERROR
        except IOError:
            read_value = READ_FILE_ERROR
        finally:
            if file and not file.closed:
                file.close()
            try:
                os.remove(file_path)
                return read_value
            except (FileNotFoundError, PermissionError) as e:
                return READ_FILE_ERROR
            except Exception as e:
                return READ_FILE_ERROR

    elif result_code == 1:
        return CONNECT_ERROR
    elif result_code == 2:
        return EXECUTE_ERROR
    elif result_code == 3:
        return ARGUMENT_ERROR
    elif result_code == 4:
        return WRITE_ERROR
