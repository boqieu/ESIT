# -*- coding: UTF-8 -*-

"""
@author:GongHao
@ide:PyCharm
@createTime:
"""
import os
import re
from os import path

import xmltodict
from lxml import etree, objectify
from ethercat import generator
import pywin.debugger as dbg

class EtherCAT_Parser:

    def __init__(self, xml_path, ):
        self.DeviceNo = 0
        self.xml_path = xml_path

    def XML_Schema_Definition(self):
        valid_dict = {}
        # 加载XML文件
        tree = etree.parse(self.xml_path)
        element = self.get_xmlpath()
        xml_dict = self.xml_to_dict(element)
        is_validate_EtherCATInfo = xml_dict.get("EtherCATInfo").get("@xsi:noNamespaceSchemaLocation")
        is_validate_Version = xml_dict.get("EtherCATInfo").get("@Version")
        # root = tree.getroot()
        # 获取文件路径
        current_path = path.abspath(f'{os.path.dirname(__file__)}/ESI_Schema_V1i14')
        # 定义XSD文件路径列表
        xsd_files = []
        # 获取xsd文件目录
        for files in os.listdir(current_path):
            if not os.path.isdir(os.path.join(current_path, files)):
                # 获取文件夹下的所有xsd文件
                if files.endswith("EtherCATInfo.xsd"):
                    xsd_files.append(current_path + "\\" + files)
                    xsd = etree.parse(current_path + "\\" + files)
                    # 根据XSD检查文件格式的语法
                    schema = etree.XMLSchema(etree=xsd)
                    if schema.validate(tree):
                        valid_dict["valid"] = True
                    else:
                        try:
                            schema.assertValid(tree)
                        except etree.DocumentInvalid:
                            errors = []
                            for error in schema.error_log:
                                errors_dict = {"error_message": error.message, "error_line": error.line}
                                errors.append(errors_dict)
                            valid_dict["valid"] = False
                            valid_dict["errors"] = errors
        return valid_dict

    def show_slavesname(self):
        ...
        # general, startup, sm, pdo, slot, dc, CoEOnline={},{},{},{},{},{},{}
        element = self.get_xmlpath()
        xml_dict = self.xml_to_dict(element)
        plural_Device, Device_slave_name = self.plural_Device_xml(xml_dict)

        return plural_Device, Device_slave_name

    def xml_para(self, slaves_id):
        self.DeviceNo = slaves_id
        element = self.get_xmlpath()
        xml_dict = self.xml_to_dict(element)
        Device = self.get_device_list(xml_dict, slaves_id)
        general = self.get_general(xml_dict)
        startup = self.get_startup(Device)
        sm = self.get_sm(Device)
        pdo = self.get_pdo(Device)
        slot_kyes = xml_dict.get("EtherCATInfo").get("Descriptions").keys()
        Modules = ""
        if "Modules" in slot_kyes:
            Modules = xml_dict.get("EtherCATInfo").get("Descriptions").get("Modules")
        elif "Slots" in slot_kyes:
            Modules = xml_dict.get("EtherCATInfo").get("Descriptions").get("Slots")
        slot = self.get_slot(Device, Modules)
        dc = self.get_dc(Device)
        CoEOnline = self.get_CoEOnline(Device)
        return general, startup, sm, pdo, slot, dc, CoEOnline

    def get_device_list(self, xml_dict, slaves_id):
        plural_Device, Device_slave_name = self.plural_Device_xml(xml_dict)
        if plural_Device:
            print(f"plural_Device:{slaves_id}")
            Device = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device")[slaves_id]
        else:
            print("plural_Device:F")
            Device = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device")
        return Device

    def get_xmlpath(self):
        # 去掉xml文件中的注释
        parser = etree.XMLParser(remove_comments=True)
        tree = objectify.parse(self.xml_path, parser=parser)
        root = tree.getroot()
        return root

    def xml_to_dict(self, element):
        # 将XML字符串转换为Element对象
        string = etree.tostring(element, encoding='utf-8').strip().decode('utf-8')
        # 将Element对象转换为字典形式
        xml_dict = xmltodict.parse(string, attr_prefix='@', cdata_key='#text')
        self.Device_No = len(xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device"))
        # 将字典转换为JSON字符串
        # json_str = json.dumps(xml_dict, indent=4)
        return xml_dict

    # XML中有多个设备
    def plural_Device_xml(self, xml_dict):
        plural_Device = False
        Devices_slave = []
        slave_ProductCode = ""
        Device_list = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device")
        if isinstance(Device_list, list):
            plural_Device = True
            for Device in Device_list:
                slave = {}
                # ProductCode = Device.get("Type").get("@ProductCode")
                RevisionNo = Device.get("Type").get("@RevisionNo").replace("#", "0")
                Name = Device.get("Name")
                if isinstance(Name, list):
                    Name = Name[0]
                try:
                    slave_name = Name.get("#text")
                except:
                    slave_name = Name
                # 根据ProductCode，过滤相同设备
                slave["Name"] = slave_name
                slave["RevisionNo"] = RevisionNo
                Devices_slave.append(slave)

        return plural_Device, Devices_slave

    def get_general(self, xml_dict):
        general_dict = {}
        general = []
        Vendor = xml_dict.get("EtherCATInfo").get("Vendor")
        Vendor["Id"] = hex(int(Vendor.get("Id").replace("#", "0"), 16))
        Device = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device")
        # 针对倍福的xml（倍福xml中多个设备在同一个xml中）,根据选择的设备名称对应的DeviceNo获取相应的Device
        if isinstance(Device, list):
            ProductCode = Device[self.DeviceNo].get("Type").get("@ProductCode").replace("#", "0")
            Vendor["ProductCode"] = ProductCode
            Name = Device[self.DeviceNo].get("Name")
            if isinstance(Name, list):
                Name = Name[0]
            Type = Device[self.DeviceNo].get("Type")
        else:
            ProductCode = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device").get("Type").get(
                "@ProductCode").replace("#", "0")
            Vendor["ProductCode"] = ProductCode
            Name = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device").get("Name")
            if isinstance(Name, list):
                Name = Name[0]
            Type = xml_dict.get("EtherCATInfo").get("Descriptions").get("Devices").get("Device").get("Type")
        try:
            Type_name = Type.get("#text")
        except:
            Type_name = Type
        try:
            slave_name = Name.get("#text")
        except:
            slave_name = Name
        general_dict["slave_name"] = ''.join(filter(self.is_invalid_char, slave_name))
        general_dict["Type_name"] = Type_name
        general_dict["Vendor"] = Vendor
        return general_dict

    def is_invalid_char(self, c):
        # 定义哪些字符是无效的（不在有效集合中）
        valid_chars = {'.', '+', '-', '*', '/', '\\', '%', '#', '&', '^', '(', ')', ' '}
        return c not in valid_chars

    def get_startup(self, Device):
        startup_dict = {}
        Mailbox = Device.get("Mailbox")
        startup_dict["Mailbox"] = Mailbox
        return startup_dict

    def get_sm(self, Device):
        sm_dict = {}
        Sm_liat = Device.get("Sm")
        if isinstance(Sm_liat, list):
            for Sm in Sm_liat:
                Sm["@DefaultSize"] = hex(int(Sm.get("@DefaultSize", "0").replace("#", "0"), 16))
                Sm["@ControlByte"] = hex(int(Sm.get("@ControlByte", "0").replace("#", "0"), 16))
        else:
            # if Sm_liat.get("@DefaultSize") is None:
            #     Sm_liat["@DefaultSize"] = "0"
            Sm_liat["@DefaultSize"] = hex(int(Sm_liat.get("@DefaultSize", "0").replace("#", "0")))
            if Sm_liat.get("@ControlByte").replace("#", "0").startswith('0x'):
                Sm_liat["@ControlByte"] = Sm_liat.get("@ControlByte").replace("#", "0")
            else:
                Sm_liat["@ControlByte"] = hex(int(Sm_liat.get("@ControlByte").replace("#", "0")))
            Sm_liat = [Sm_liat]
        sm_dict["Sm"] = Sm_liat
        return sm_dict

    def process_pdo_entry(self, entry, is_pdo_list=False):
        """
        Process a single PDO entry, replacing '#' with '0' in indexes and handling exclude lists.
        """
        entry["Index"] = entry.get("Index").replace("#", "0")
        entries = entry.get("Entry")
        if isinstance(entries, list):
            for i, sub_entry in enumerate(entries):
                # 删除Index为0的字典
                # if int(sub_entry.get("Index").replace("#", "0"), 16) == 0:
                #     del entries[i]
                sub_entry["Index"] = sub_entry.get("Index").replace("#", "0").ljust(6, "0")
                if int(sub_entry["Index"], 16) == 0:
                    if sub_entry.get("SubIndex") is None:
                        sub_entry["SubIndex"] = "0x0"
                else:
                    sub_entry["SubIndex"] = sub_entry.get("SubIndex").replace("#", "0")
            try:
                exclude = entry.get("Exclude")
                if not isinstance(exclude, list):
                    entry["Exclude"] = [exclude.replace("#", "0")] if exclude else []
            except Exception as e:
                print(f"Error processing Exclude for RX(PDO): {e}")
        else:
            if entries:
                entries["Index"] = entries.get("Index").replace("#", "0")
                entries["SubIndex"] = entries.get("SubIndex")
            try:
                exclude = entry.get("Exclude")
                if not isinstance(exclude, list):
                    entry["Exclude"] = [exclude] if exclude else []
            except Exception as e:
                print(f"Error processing Exclude for TX(PDO): {e}")
            entry["Entry"] = [entries]
        # return entry if is_pdo_list else entries
        return entry

    def get_pdo(self, Device):
        pdo_dict = {"RxPdo": [], "TxPdo": []}  # Initialize with correct keys.
        if "RxPdo" in Device and Device["RxPdo"]:
            if not isinstance(Device["RxPdo"], list):
                Device["RxPdo"] = [Device["RxPdo"]]
            for rx_pdo in Device["RxPdo"]:
                if isinstance(rx_pdo, dict):
                    processed_entry = self.process_pdo_entry(rx_pdo, is_pdo_list=True)
                    pdo_dict["RxPdo"].append(processed_entry)
                else:
                    print("Skipping non-dictionary entry in RxPdo list.")
        if "TxPdo" in Device and Device["TxPdo"]:
            if not isinstance(Device["TxPdo"], list):
                Device["TxPdo"] = [Device["TxPdo"]]
            for tx_pdo in Device["TxPdo"]:
                if isinstance(tx_pdo, dict):
                    processed_entry = self.process_pdo_entry(tx_pdo, is_pdo_list=True)
                    pdo_dict["TxPdo"].append(processed_entry)
                else:
                    print("Skipping non-dictionary entry in TxPdo list.")
        return pdo_dict

    def get_slot(self, Device, Modules):
        slot_dict = {}
        if Modules is not None and Modules != "":
            slot_dict["Modules"] = Modules
        Slots = Device.get("Slots")
        slot_dict["Slots"] = Slots
        return slot_dict

    def get_dc(self, Device):
        dc_dict = {}
        Dc = Device.get("Dc")
        if not Dc:  #len():
            dc_dict["Dc"] = False
            return dc_dict
        if isinstance(Device.get("Dc")['OpMode'], list):
            for dc_sync in Device.get("Dc")['OpMode']:
                if dc_sync['Name'] == 'DC' and dc_sync['Desc'] == 'DC-Synchron':
                    Dc = True
                else:
                    Dc = False
        dc_dict["Dc"] = Dc
        return dc_dict

    def get_CoEOnline(self, Device):
        CoEOnline_dict = {}
        Profile = Device.get("Profile")
        CoEOnline_dict["Profile"] = Profile
        return CoEOnline_dict


if __name__ == '__main__':
    xml_path = "../test_files/DEPUSH-DRE2008-LAN9252-AD-8Ch.xml"
    filenameURL = "../test_files"
    data = {}
    is_valid = EtherCAT_Parser(xml_path).XML_Schema_Definition()
    plural_Device, Device_slave_name = EtherCAT_Parser(xml_path).show_slavesname()
    if plural_Device:
        slaves_id = 0
        general, startup, sm, pdo, slot, dc, CoEOnline = EtherCAT_Parser(xml_path).xml_para(slaves_id)
    else:
        slaves_id = 0
        general, startup, sm, pdo, slot, dc, CoEOnline = EtherCAT_Parser(xml_path).xml_para(slaves_id)
    # print(is_valid)
