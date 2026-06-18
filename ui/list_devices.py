# coding:utf-8
import sys
import os
import re

sys.path.append(os.path.abspath("."))
from ethercat.parser import EtherCAT_Parser


def extract_device_name(full_name):
    """从完整设备名称中提取简短名称（不带描述部分）"""
    match = re.match(r'^([A-Za-z0-9\-]+)', full_name)
    if match:
        return match.group(1)
    return full_name


def list_devices(xml_file):
    """列出XML文件中的所有设备并生成命令行"""
    if not os.path.exists(xml_file):
        print(f"Error: File not found - {xml_file}")
        return
    
    parser = EtherCAT_Parser(xml_file)
    valid_dict = parser.XML_Schema_Definition()
    valid_dict['valid'] = True
    
    if not valid_dict['valid']:
        print(f"Error: XSD validation failed, file {xml_file} is not compliant with EtherCAT standard")
        for error in valid_dict['errors']:
            print(f"  Line {error['error_line']}: {error['error_message']}")
        return
    
    plural_Device, Device_slave = parser.show_slavesname()
    
    if not Device_slave:
        print(f"No devices found in {xml_file}")
        return
    
    print(f"{xml_file} Device List:")
    print("-" * 60)
    
    unique_devices = {}
    for slave in Device_slave:
        full_name = slave.get("Name", "Unknown")
        short_name = extract_device_name(full_name)
        revision = slave.get("RevisionNo", "Unknown")
        
        if short_name not in unique_devices:
            unique_devices[short_name] = revision
            print(f"  {short_name} - Revision: {revision}")
    
    print()
    print("Generated Commands:")
    print("-" * 60)
    
    for short_name in unique_devices:
        print(f'python ui\\main.py "{xml_file}" {short_name}')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python list_devices.py <xml_file>")
        print("Example: python list_devices.py \"Beckhoff EJ3xxx.xml\"")
        sys.exit(1)
    
    xml_file = sys.argv[1]
    
    list_devices(xml_file)
