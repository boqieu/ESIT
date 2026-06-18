# coding:utf-8

import os
from ethercat.parser import EtherCAT_Parser


xml_path = "../test_files/TSVB_EA_V1.8_20200908.xml"
parser = EtherCAT_Parser(xml_path)
is_valid = parser.XML_Schema_Definition()

if is_valid:
    general, startup, sm, pdo, slot, dc, CoEOnline = parser.xml_para()

print(general)
print(startup)