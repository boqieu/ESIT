# -*- coding: UTF-8 -*-

"""
@author:GongHao
@ide:PyCharm
@createTime:
"""
import pywin.debugger as dbg

class GenerateTXT:
    """
    定义的数据格式：
    title: {'Slave_Id': '0', 'product_code': '0x00000002', 'VID': '0x168', 'slave_name': 'STFEC'}
    ec_pdo_entry_info_t: [{'BitLen': '16', 'Index': '0x6040', 'SubIndex': '0x0', 'Name': 'ControlWord', 'DataType': 'UINT16'}, {'BitLen': '8', 'Index': '0x6060', 'SubIndex': '0x0', 'Name': 'Modes of Operation', 'DataType': 'UINT8'}, {'BitLen': '32', 'Index': '0x607a', 'SubIndex': '0x0', 'Name': 'Target Position', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6081', 'SubIndex': '0x0', 'Name': 'Profile velocity', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6083', 'SubIndex': '0x0', 'Name': 'Profile acceleration', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6084', 'SubIndex': '0x0', 'Name': 'Profile deceleration', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60ff', 'SubIndex': '0x0', 'Name': 'Target Velocity', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60fe', 'SubIndex': '0x1', 'Name': 'Physical outputs', 'DataType': 'UINT32'}, {'BitLen': '16', 'Index': '0x60b8', 'SubIndex': '0x0', 'Name': 'Touch Probe Function', 'DataType': 'UINT16'}, {'BitLen': '16', 'Index': '0x603f', 'SubIndex': '0x0', 'Name': 'ErrorCode', 'DataType': 'UINT16'}, {'BitLen': '16', 'Index': '0x6041', 'SubIndex': '0x0', 'Name': 'StatusWord', 'DataType': 'UINT16'}, {'BitLen': '8', 'Index': '0x6061', 'SubIndex': '0x0', 'Name': 'Modes of Operation Display', 'DataType': 'UINT8'}, {'BitLen': '32', 'Index': '0x6064', 'SubIndex': '0x0', 'Name': 'Position Actual Value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x606c', 'SubIndex': '0x0', 'Name': 'Velocity Actual Value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60fd', 'SubIndex': '0x0', 'Name': 'Digital Inputs', 'DataType': 'UINT32'}, {'BitLen': '16', 'Index': '0x60b9', 'SubIndex': '0x0', 'Name': 'Touch Probe Status', 'DataType': 'UINT16'}, {'BitLen': '32', 'Index': '0x60ba', 'SubIndex': '0x0', 'Name': 'Touch probe pos1 pos value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bb', 'SubIndex': '0x0', 'Name': 'Touch probe pos1 neg value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bc', 'SubIndex': '0x0', 'Name': 'Touch probe pos2 pos value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bd', 'SubIndex': '0x0', 'Name': 'Touch probe pos2 neg value', 'DataType': 'UINT32'}]
    ec_pdo_info_t: [{'Index': '0x1600', 'Name': 'RxPDO0', 'EntryNo': 3}, {'Index': '0x1601', 'Name': 'RxPDO1', 'EntryNo': 3}, {'Index': '0x1602', 'Name': 'RxPDO2', 'EntryNo': 1}, {'Index': '0x1603', 'Name': 'RxPDO3', 'EntryNo': 2}, {'Index': '0x1a00', 'Name': 'TxPDO0', 'EntryNo': 3}, {'Index': '0x1a01', 'Name': 'TxPDO1', 'EntryNo': 1}, {'Index': '0x1a02', 'Name': 'TxPDO2', 'EntryNo': 1}, {'Index': '0x1a03', 'Name': 'TxPDO3', 'EntryNo': 6}]
    ec_sync_info_t: {'SM_3': 4, 'SM_2': 4}
    tl_rcode: [{'BitLen': '16', 'Index': '0x6040', 'SubIndex': '0x0', 'Name': 'ControlWord', 'DataType': 'UINT16'}, {'BitLen': '8', 'Index': '0x6060', 'SubIndex': '0x0', 'Name': 'Modes of Operation', 'DataType': 'UINT8'}, {'BitLen': '32', 'Index': '0x607a', 'SubIndex': '0x0', 'Name': 'Target Position', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6081', 'SubIndex': '0x0', 'Name': 'Profile velocity', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6083', 'SubIndex': '0x0', 'Name': 'Profile acceleration', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x6084', 'SubIndex': '0x0', 'Name': 'Profile deceleration', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60ff', 'SubIndex': '0x0', 'Name': 'Target Velocity', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60fe', 'SubIndex': '0x1', 'Name': 'Physical outputs', 'DataType': 'UINT32'}, {'BitLen': '16', 'Index': '0x60b8', 'SubIndex': '0x0', 'Name': 'Touch Probe Function', 'DataType': 'UINT16'}]
    tl_pcode: [{'BitLen': '16', 'Index': '0x603f', 'SubIndex': '0x0', 'Name': 'ErrorCode', 'DataType': 'UINT16'}, {'BitLen': '16', 'Index': '0x6041', 'SubIndex': '0x0', 'Name': 'StatusWord', 'DataType': 'UINT16'}, {'BitLen': '8', 'Index': '0x6061', 'SubIndex': '0x0', 'Name': 'Modes of Operation Display', 'DataType': 'UINT8'}, {'BitLen': '32', 'Index': '0x6064', 'SubIndex': '0x0', 'Name': 'Position Actual Value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x606c', 'SubIndex': '0x0', 'Name': 'Velocity Actual Value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60fd', 'SubIndex': '0x0', 'Name': 'Digital Inputs', 'DataType': 'UINT32'}, {'BitLen': '16', 'Index': '0x60b9', 'SubIndex': '0x0', 'Name': 'Touch Probe Status', 'DataType': 'UINT16'}, {'BitLen': '32', 'Index': '0x60ba', 'SubIndex': '0x0', 'Name': 'Touch probe pos1 pos value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bb', 'SubIndex': '0x0', 'Name': 'Touch probe pos1 neg value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bc', 'SubIndex': '0x0', 'Name': 'Touch probe pos2 pos value', 'DataType': 'UINT32'}, {'BitLen': '32', 'Index': '0x60bd', 'SubIndex': '0x0', 'Name': 'Touch probe pos2 neg value', 'DataType': 'UINT32'}]
    """
    # 伺服映射配置,全部小写
    AXIS_INPUT_MAPPING = {
        "0x6041": ("StatusWords", "EC_READ_U16"),
        "0x6061": ("ActualModes", "EC_READ_U8"),
        "0x6077": ("ActualTorques", "EC_READ_U16"),
        "0x6078": ("ActualCurrents", "EC_READ_U16"),
        "0x6064": ("Position_Actual", "EC_READ_U32", True)  # 32位特殊处理
    }
    # ActualCurrents ActualTorques ActualModes
    AXIS_OUTPUT_MAPPING = {
        "0x6040": ("ControlWords", "EC_WRITE_U16", True),  # 带状态检查
        "0x6060": ("TargetModes", "EC_WRITE_U8"),
        "0x6071": ("TargetTorques", "EC_WRITE_U16"),
        "0x607a": ("(Interpolation_data", "EC_WRITE_U32", True)  # 32位特殊处理 ·
    }

    def __init__(self, filenameURL):
        self.slave_name = None
        self.filenameURL = filenameURL
        self.Text = ""
        self.sm_counts = {"0": 0, "1": 0, "2": 0, "3": 0}  # 初始化字典
        self.RxPdo_index_len = 0
        self.TxPdo_index_len = 0
        self.axis_index = 0

    def generate(self, info):
        self.general(info["general"])
        pdo_array = []
        RxPdo_pdo = []
        TxPdo_pdo = []
        RxPdo = []
        TxPdo = []
        PDO = []
        SM_pdo_quantity = {"sm0": 0, "sm1": 0, "sm2": 0, "sm3": 0}
        for pdo in info["pdo"]["pdo"]:
            if pdo["SM"] != "" and pdo["SM"] is not None:
                if pdo["SM"] == "0":
                    SM_pdo_quantity["sm0"] += 1
                elif pdo["SM"] == "1":
                    SM_pdo_quantity["sm1"] += 1
                elif pdo["SM"] == "2":
                    SM_pdo_quantity["sm2"] += 1
                elif pdo["SM"] == "3":
                    SM_pdo_quantity["sm3"] += 1
                pdo_array.append(pdo)
            if pdo["PDOType"] == "RxPdo":
                RxPdo.append(pdo["Content"])
                RxPdo_pdo.append(pdo)
            elif pdo["PDOType"] == "TxPdo":
                TxPdo.append(pdo["Content"])
                TxPdo_pdo.append(pdo)
            for sublist in pdo["Content"]:
                PDO.append(sublist)

        self.data_area(RxPdo + TxPdo)
        self.ec_pdo_entry_info_t(RxPdo + TxPdo)
        self.ec_pdo_info_t(RxPdo_pdo + TxPdo_pdo)
        self.ec_sync_info_t(info["pdo"]["sm"])
        self.process_data(PDO)
        self.tl_icode()
        self.sdo(info.get("startup", ""))
        self.dc(info['dc']["DC"])
        self.tl_rcode(TxPdo, info["general"])
        self.tl_pcode(RxPdo, info["general"])
        self.annotation(RxPdo, TxPdo, info["general"])
        self.open_file()

    def open_file(self):
        with open(self.filenameURL + "/" + self.slave_name + ".txt", "w", encoding='utf-8') as fw:
            fw.write(self.Text)
            fw.close()

    """ 
    ******* //tl[0] ccode **********#
    //# define ESLV_ALIAS_POS_%(nodeid)d  0, %(nodeid)d//SlavesName
    //# define SlavesName_VID_PCODE 0xXXXXXXXX, 0xXXXXXXXX//SlavesName
    """

    def general(self, general):
        # self.slave_name = general["Name"]
        self.slave_name = general["Name"]
        VID = general["Vendor ID"]
        product_code = general["Product ID"]
        self.Text += "//tl[0] ccode \n//%(nodeid)d \n"
        self.Text += "# define ESLV_ALIAS_POS_%(nodeid)d  0, %(nodeid)d//{} \n".format(self.slave_name)
        self.Text += "# define {}_VID_PCODE {}, {}//{} \n".format(self.slave_name.upper(), VID, product_code,
                                                                  self.slave_name)
        return self.Text

    """ 
    # //static uint{bit}_t {SlavesName}_{index}_{subindex}_%(nodeid)d = 0;SubIndex 001
    """

    def data_area(self, pdo):
        for Entrys in pdo:
            Bit_SubIndex = 0
            for Entry in Entrys:
                # 重置检查：防止位域累积导致跳过Entry处理
                if Bit_SubIndex == 8:
                    Bit_SubIndex = 0

                index = Entry["Index"]
                SubIndex = Entry["SubIndex"]
                BitLen = Entry["Size"]

                # 统一文本生成模板（减少重复代码）
                line_template = "static uint32_t {}_{}_{}_%(nodeid)d = 0; /*{}*/\n"
                line = line_template.format(
                    self.slave_name.lower(), index, SubIndex, Entry["Name"]
                )

                # 多分支合并：8/16/32位直接处理
                if BitLen in (8, 16, 32):
                    self.Text += line
                # 小位域处理：累积位域并动态重置
                elif BitLen < 8:
                    Bit_SubIndex += BitLen
                    if Bit_SubIndex == 1:
                        self.Text += line
                        self.RxPdo_index_len += 1
                    # 累积到8位时重置（避免遗漏后续位域）
                    if Bit_SubIndex == 8:
                        Bit_SubIndex = 0
        return self.Text

    def ec_pdo_entry_info_t(self, pdo):
        self.Text += "ec_pdo_entry_info_t slave_%(nodeid)d_pdo_entries[] = { \n"
        for Entrys in pdo:
            for Entry in Entrys:
                Index = Entry["Index"]
                SubIndex = Entry["SubIndex"]
                BitLen = Entry["Size"]
                self.Text += "    {{ {}, {}, {} }}, /*{}*/\n".format(Index, SubIndex,
                                                                     BitLen, Entry["Name"])

        self.Text += "}; \n"
        return self.Text

    """ 
    ec_pdo_info_t slave_%(nodeid)d_pdos[] = { 
    {0x1600, 64, slave_%(nodeid)d_pdo_entries + 0}, 
    {0x1a00, 64, slave_%(nodeid)d_pdo_entries + 64}, 
    }; 
    """

    def ec_pdo_info_t(self, pdo_dict):
        """sm_no = max(self.RxPdo_config.get("Sm"),self.TxPdo_config.get("Sm"))
        for i in sm_no:
            i += len(self.RxPdo_entry_config.get("RxPdo"))"""
        self.Text += "ec_pdo_info_t slave_%(nodeid)d_pdos[] = { \n"
        count = 0

        for i in range(len(pdo_dict)):
            if pdo_dict[i]["SM"] != "" and pdo_dict[i]["SM"] is not None:
                EntryNo = len(pdo_dict[i]["Content"])
                sm = pdo_dict[i].get("SM")
                if sm in self.sm_counts:
                    self.sm_counts[sm] += 1
                if i == 0:
                    self.Text += "    {{{}, {}, slave_%(nodeid)d_pdo_entries + {}}}, /*{}*/\n".format(
                        pdo_dict[i]["Index"],
                        EntryNo, 0, pdo_dict[i]["Name"])
                else:
                    count += len(pdo_dict[i - 1]["Content"])
                    self.Text += "    {{{}, {}, slave_%(nodeid)d_pdo_entries + {}}}, /*{}*/\n".format(
                        pdo_dict[i]["Index"],
                        EntryNo, count, pdo_dict[i]["Name"])
        self.Text += "}; \n"
        return self.Text

    """
    ec_sync_info_t slave_%(nodeid)d_syncs[] = { 
    {0, EC_DIR_OUTPUT, 1, slave_%(nodeid)d_pdos + 0, EC_WD_DISABLE}, 
    {1, EC_DIR_INPUT, 1, slave_%(nodeid)d_pdos+1, EC_WD_DISABLE}, 
    {0xff} 
    }; 
    """

    def ec_sync_info_t(self, SM):
        self.Text += "ec_sync_info_t slave_%(nodeid)d_syncs[] = { \n"
        for i, sm in enumerate(SM):
            # 提取并转换control_byte的二进制位
            control_byte = int(sm.get("ControlByte")[2:], 16)  # 直接转为整数，无需字符串截取
            control_bits = [
                (control_byte >> i) & 1  # 从右往左依次提取每一位（索引0为最低位）
                for i in range(8)
            ]
            # 创建operation_mode字典
            mode_mapping = {
                (0, 0): "Buffered",
                (1, 0): "Mailbox",
                (0, 1): "Reserved",
                (1, 1): "Reserved"
            }
            operation_mode = mode_mapping.get(
                (control_bits[1], control_bits[0]),  # 第0-1位（最低两位）
                None
            )
            # 寄存器方向（第2-3位）
            dir_mapping = {
                (0, 0): "EC_DIR_INPUT",
                (0, 1): "EC_DIR_OUTPUT",
            }
            ec_dir = dir_mapping.get(
                (control_bits[3], control_bits[2]),  # 第2-3位
                None
            )
            # 事件寄存器中断（第4位）
            ec_event = "EC_WD_ENABLE" if control_bits[4] else "EC_WD_DISABLE"
            # PDI看门狗（第5位）
            pdi_wd = "EC_WD_ENABLE" if control_bits[5] else "EC_WD_DISABLE"
            # EC看门狗（第6位）
            ec_wd = "EC_WD_ENABLE" if control_bits[6] else "EC_WD_DISABLE"
            if sm["SM"] == "0":
                Sm_No = 0
            else:
                Sm_No += self.sm_counts.get(str(int(sm["SM"]) - 1))
            sm_quantity = self.sm_counts.get(sm["SM"])
            no_pdos = "NULL"
            if self.sm_counts.get(sm["SM"]) != 0:
                no_pdos = "slave_%(nodeid)d_pdos+" + str(Sm_No)
            self.Text += "    {{{}, {}, {}, {}, {}}}, \n".format(sm["SM"], ec_dir,
                                                                 sm_quantity, no_pdos,
                                                                 ec_wd)
        self.Text += "    {0xff} \n"
        self.Text += "}; \n"
        return self.Text

    """
    // process data
    """

    def process_data(self, pdo_Entrys):
        self.Text += "// process data \n"
        self.Text += "#define domain_regs_%(nodeid)d \ \n"
        # {ESLV_ALIAS_POS_%(nodeid)d, IHSV5760EC_VID_PCODE, 0x6040, 0, &ihsv5760ec_6040_0_%(nodeid)d, NULL}, \
        Bit_SubIndex = 0
        for i, Entry in enumerate(pdo_Entrys):
            index = Entry["Index"]
            SubIndex = Entry["SubIndex"]
            BitLen = Entry["Size"]
            i += 1
            if i == len(pdo_Entrys):
                # self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}}, \n".format(
                #     self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
                if BitLen == 8 or BitLen == 16:
                    self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}}, \n".format(
                        self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
                elif BitLen < 8 and Bit_SubIndex != 8:
                    Bit_SubIndex += BitLen
                    if Bit_SubIndex == 1:
                        self.RxPdo_index_len += 1
                        self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}}, \n".format(
                            self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
                    elif Bit_SubIndex <= 8:
                        continue
                    elif Bit_SubIndex == 8:
                        Bit_SubIndex = 0
                elif BitLen == 32:

                    self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}}, \n".format(
                        self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
            else:
                # self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}},\ \n".format(
                #     self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)

                if BitLen == 8 or BitLen == 16:
                    self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}},\ \n".format(
                        self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
                elif BitLen < 8 and Bit_SubIndex != 8:
                    Bit_SubIndex += BitLen
                    if Bit_SubIndex == 1:
                        self.RxPdo_index_len += 1
                        self.Text += "{{ESLV_ALIAS_POS_%(nodeid )d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}},\ \n".format(
                            self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
                    elif Bit_SubIndex <= 8:
                        continue
                    elif Bit_SubIndex == 8:
                        Bit_SubIndex = 0
                elif BitLen == 32:
                    self.Text += "{{ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE, {}, {}, &{}_{}_{}_%(nodeid)d, NULL}},\ \n".format(
                        self.slave_name, index, SubIndex, self.slave_name.lower(), index, SubIndex)
        return self.Text

    # tl[1] icode
    def tl_icode(self):
        self.Text += "/****************************************/ \n"
        self.Text += "//tl[1] icode \n"
        self.Text += "{}_%(nodeid)d_config = ecrt_master_slave_config(master, ESLV_ALIAS_POS_%(nodeid)d, {}_VID_PCODE); \n".format(
            self.slave_name.lower(),
            self.slave_name)  # kebf6k_%(nodeid)d_config = ecrt_master_slave_config(master, ESLV_ALIAS_POS_%(nodeid)d, KEBF6K_VID_PCODE);
        self.Text += "if (!{}_%(nodeid)d_config) {{ \n".format(self.slave_name.lower())
        self.Text += "\tfprintf(stderr, '[HPAC]Failed to get slave configuration.\\n'); \n"
        self.Text += "\treturn -1;\n"
        self.Text += "}\n"
        self.Text += "if (ecrt_slave_config_pdos({}_%(nodeid)d_config, EC_END, slave_%(nodeid)d_syncs)) {{ \n".format(
            self.slave_name.lower())
        self.Text += "\tfprintf(stderr, '[HPAC]Failed to configure PDOs.\\n'); \n"
        self.Text += "\treturn -1; \n"
        self.Text += "} \n"
        return self.Text

    def sdo(self, sdo):
        #ecrt_slave_config_sdo32(gl20rtuect_%(nodeid)d_config,0xF030,0x1,0x10F41030);
        for InitCmd in sdo:
            bit = InitCmd.get("BitLen", "32")
            index = InitCmd.get("Index")
            SubIndex = InitCmd.get("SubIndex")
            Data = hex(int(InitCmd.get("Data")))
            self.Text += f"ecrt_slave_config_sdo{bit}({self.slave_name.lower()}_%(nodeid)d_config,{index},{SubIndex},{Data});\n"

    def dc(self, DC):
        if DC:
            self.Text += "#ifdef DC \n"
            self.Text += "\tecrt_slave_config_dc({}_%(nodeid)d_config, 0x300, common_ticktime__, common_ticktime__/2, 0, 0); \n".format(
                self.slave_name.lower())
            self.Text += "#endif \n"
        return self.Text

    def _add_comment(self, comment):
        """添加注释到代码中"""
        self.Text += f"/****************************************/\n"  # *号长度是固定的，这个是截取判断标准，不能更改
        self.Text += f"//{comment}\n"

    def _handle_axis_input(self, entry, bit_len):
        """处理伺服输入的特殊映射"""
        handler = self.AXIS_INPUT_MAPPING.get(str(entry["Index"]).lower())
        if not handler:
            return False

        var_name, func, is_32bit = handler if len(handler) == 3 else (*handler, False)
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"

        if is_32bit:
            self.Text += (f"U32_16({func}(domain0_pd + {idx_str}_%(nodeid)d), "
                          f"Position_Actual_High[%(axno)d+{self.axis_index}], "
                          f"Position_Actual_Low[%(axno)d+{self.axis_index}]);\n")
        else:
            self.Text += f"{var_name}[%(axno)d+{self.axis_index}] = {func}(domain0_pd + {idx_str}_%(nodeid)d+{self.axis_index});\n"
        # if
        # self.axis_index += 1

        return True

    def _handle_axis_output(self, entry, bit_len):
        """处理伺服输出的特殊映射"""
        handler = self.AXIS_OUTPUT_MAPPING.get(str(entry["Index"]).lower())

        if not handler:
            return False

        var_name, func, has_check = handler if len(handler) == 3 else (*handler, False)
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"

        if has_check and entry['Index'].lower() == "0x6040":  # 0x6040特殊处理
            self.Text += f"#if 1\n"
            self.Text += f"if ((StatusWords[%(axno)d+{self.axis_index}] & 0x0008) == 0x0008)\n"
            self.Text += f"\tEC_WRITE_U16(domain0_pd + {idx_str}_%(nodeid)d, 128);\n"
            self.Text += f"else\n"
            self.Text += f"\tEC_WRITE_U16(domain0_pd + {idx_str}_%(nodeid)d, {var_name}[%(axno)d+{self.axis_index}]);\n"
            self.Text += f"#endif\n"
            return True

        if bit_len == 32:  # 32位处理
            if has_check and entry['Index'].lower() == "0x607a":
                self.Text += (f"{func}(domain0_pd + {idx_str}_%(nodeid)d, "
                              f"U16_32(Interpolation_data_records_high[%(axno)d+{self.axis_index}], "
                              f"Interpolation_data_records_low[%(axno)d+{self.axis_index}]));\n")
            else:
                self.Text += (f"{func}(domain0_pd + {idx_str}_%(nodeid)d, "
                              f"U16_32({var_name}[%(axno)d+{self.axis_index + 1}], "
                              f"{var_name}[%(axno)d+{self.axis_index}]));\n")

        else:
            self.Text += f"{func}(domain0_pd + {idx_str}_%(nodeid)d, {var_name}[%(axno)d+{self.axis_index}]);\n"
        # self.axis_index += 1

        return True

    def tl_rcode(self, TxPdo, general):
        """优化后的接收PDO处理函数"""
        self._add_comment("tl[2] rcode")

        slave_type_index = general.get("SlavesType")
        data_type_input, data_index_type_input, data_type_output, data_index_type_output, axis_data_index_type = SlaveType(
            slave_type_index).slave_distinguish()
        # data_type_input, _, _, _, axis_data_index_type = SlaveType(slave_type_index).slave_distinguish()

        # 处理位打包的临时变量
        bit_buffer = {"offset": 0, "start_index": None, "start_entry": None}
        data_index = 0
        self.axis_index = 0

        for txpdo in TxPdo:
            for entry in txpdo:
                bit_len = int(entry["Size"])
                index_key = entry["Index"]

                # 处理伺服特殊输入
                if axis_data_index_type and self._handle_axis_input(entry, bit_len):
                    continue

                # 位打包处理
                if bit_len < 8:
                    self._process_bit_entry(entry, bit_len, bit_buffer,
                                            data_type_input, data_index_type_input, data_index)
                    continue

                # 完整字节处理
                self._process_full_byte(entry, bit_len, data_type_input, data_index_type_input, data_index)
                data_index += (2 if bit_len == 32 else 1)

        # 处理剩余的位数据
        if bit_buffer["offset"] > 0:
            self.Text += self._generate_bit_read(bit_buffer, data_type_input, data_index)
            data_index += 1

        return self.Text

    def _process_bit_entry(self, entry, bit_len, buffer, data_type, data_index_type, data_index):
        """处理位打包条目"""
        if buffer["offset"] == 0:
            buffer["start_entry"] = entry
            buffer["start_index"] = data_index
            buffer["offset"] += bit_len
        if buffer["offset"] >= 8:
            self.Text += self._generate_bit_read(buffer, data_type, data_index_type)
            data_index += 1
            buffer["offset"] = 0
            buffer["start_entry"] = None

    def _generate_bit_read(self, buffer, data_type, data_index_type):
        """生成位读取代码"""
        entry = buffer["start_entry"]
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"
        return (f"{data_type}[%({data_index_type})d+{buffer['start_index']}] = "
                f"EC_READ_U8(domain0_pd + {idx_str}_%(nodeid)d);\n")

    def _process_full_byte(self, entry, bit_len, data_type, data_index_type, data_index):
        """处理完整字节的条目"""
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"
        if bit_len == 32:
            self.Text += (f"U32_16(EC_READ_U32(domain0_pd + {idx_str}_%(nodeid)d), "
                          f"{data_type}[%({data_index_type})d+{data_index + 1}], "
                          f"{data_type}[%({data_index_type})d+{data_index}]);\n")
        else:
            self.Text += (f"{data_type}[%({data_index_type})d+{data_index}] = "
                          f"EC_READ_U{bit_len}(domain0_pd + {idx_str}_%(nodeid)d);\n")

    def tl_pcode(self, RxPdo, general):
        """优化后的发送PDO处理函数"""
        self._add_comment("tl[3] pcode")

        slave_type_index = general.get("SlavesType")
        # _, _, data_type_output, _, axis_data_index_type = SlaveType(slave_type_index).slave_distinguish()
        data_type_input, data_index_type_input, data_type_output, data_index_type_output, axis_data_index_type = SlaveType(
            slave_type_index).slave_distinguish()

        # 处理位打包的临时变量
        bit_buffer = {"offset": 0, "start_index": None, "start_entry": None}
        data_index = 0
        self.axis_index = 0

        for rxpdo in RxPdo:
            for entry in rxpdo:
                bit_len = int(entry["Size"])
                index_key = entry["Index"]
                # 处理伺服特殊输出
                if axis_data_index_type and self._handle_axis_output(entry, bit_len):
                    continue

                # 位打包处理
                if bit_len < 8:
                    self._process_bit_write(entry, bit_len, bit_buffer,
                                            data_type_output, data_index_type_output, data_index)
                    continue

                # 完整字节处理
                self._process_full_byte_write(entry, bit_len, data_type_output, data_index_type_output, data_index)
                data_index += (2 if bit_len == 32 else 1)

        # 处理剩余的位数据
        # dbg.set_trace()
        if bit_buffer["offset"] > 0:
            self.Text += self._generate_bit_write(bit_buffer, data_type_output, data_index)
            data_index += 1

        return self.Text, data_index

    def _process_bit_write(self, entry, bit_len, buffer, data_type, data_index_type, data_index):
        """处理位写入条目"""
        if buffer["offset"] == 0:
            buffer["start_entry"] = entry
            buffer["start_index"] = data_index

        buffer["offset"] += bit_len

        if buffer["offset"] >= 8:
            self.Text += self._generate_bit_write(buffer, data_type, data_index_type, data_index)
            data_index += 1
            buffer["offset"] = 0
            buffer["start_entry"] = None

    def _generate_bit_write(self, buffer, data_type, data_index_type, data_index):
        """生成位写入代码"""
        entry = buffer["start_entry"]
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"
        return (f"EC_WRITE_U8(domain0_pd + {idx_str}_%(nodeid)d, "
                f"{data_type}[%({data_index_type})d+{buffer['start_index']}]);\n")

    def _process_full_byte_write(self, entry, bit_len, data_type, data_index_type, data_index):
        """处理完整字节的写入"""
        idx_str = f"{self.slave_name.lower()}_{entry['Index']}_{entry['SubIndex']}"
        if bit_len == 32:
            self.Text += (f"EC_WRITE_U32(domain0_pd + {idx_str}_%(nodeid)d, "
                          f"U16_32({data_type}[%({data_index_type})d+{data_index + 1}], "
                          f"{data_type}[%({data_index_type})d+{data_index}]));\n")
        else:
            self.Text += (f"EC_WRITE_U{bit_len}(domain0_pd + {idx_str}_%(nodeid)d, "
                          f"{data_type}[%({data_index_type})d+{data_index}]);\n")

    def annotation(self, RxPdo, TxPdo, general):
        self.Text += "/****************************************/ \n"
        slave_type_index = general.get("SlavesType")
        data_type_input, data_index_type_input, data_type_output, data_index_type_output, axis_data_index_type = SlaveType(
            slave_type_index,
            ).slave_distinguish()
        # 定义备注内容
        # 提示 BUF_WRITE 的每个地址对应PDO的名称
        #  BUF_READ(x,0)==>Name_1;......BUF_READ(x,n)==>Name_n;BUF_WRITE(x,0)==>Name_1;......BUF_WRITE(x,n)==>Name_n;
        SlavesType = ["模拟量设备", "数字量设备", "伺服控制器", "一般设备"]
        BUF_TYPE = 0
        if slave_type_index == 0:
            BUF_TYPE = 3
        elif slave_type_index == 1:
            BUF_TYPE = 2
        elif slave_type_index == 3:
            BUF_TYPE = 5
        if axis_data_index_type is not None:
            pass
        elif slave_type_index is not None:
            Bit_SubIndex = 0
            for rxpdo in RxPdo:
                for i, rxpdo_info in enumerate(rxpdo):
                    BitLen = rxpdo_info["Size"]
                    if BitLen == 8 or BitLen == 16:
                        name = rxpdo_info.get("Name")
                        self.Text += "BUF_WRITE({},{})==>{};".format(BUF_TYPE, i, name)
                    elif BitLen < 8 and Bit_SubIndex != 8:
                        Bit_SubIndex += BitLen
                        if Bit_SubIndex == 1:
                            self.RxPdo_index_len += 1
                            name = rxpdo_info.get("Name")
                            self.Text += "BUF_WRITE({},{})==>{};".format(BUF_TYPE, i, name)
                        elif Bit_SubIndex <= 8:
                            continue
                        elif Bit_SubIndex == 8:
                            Bit_SubIndex = 0
                    elif BitLen == 32:
                        name = rxpdo_info.get("Name")
                        self.Text += "BUF_WRITE({},{})==>{};".format(BUF_TYPE, i, name + "_high")
                        self.Text += "BUF_WRITE({},{})==>{};".format(BUF_TYPE, i + 1, name + "_low")
            Bit_SubIndex = 0
            for txpdo in TxPdo:
                for i, txpdo_info in enumerate(txpdo):
                    BitLen = txpdo_info["Size"]
                    if BitLen == 8 or BitLen == 16:
                        name = txpdo_info.get("Name")
                        self.Text += "BUF_READ({},{})==>{};".format(BUF_TYPE, i, name)
                    elif BitLen < 8 and Bit_SubIndex != 8:
                        Bit_SubIndex += BitLen
                        if Bit_SubIndex == 1:
                            self.RxPdo_index_len += 1
                            name = txpdo_info.get("Name")
                            self.Text += "BUF_READ({},{})==>{};".format(BUF_TYPE, i, name)
                        elif Bit_SubIndex <= 8:
                            continue
                        elif Bit_SubIndex == 8:
                            Bit_SubIndex = 0
                    elif BitLen == 32:
                        name = txpdo_info.get("Name")
                        self.Text += "BUF_READ({},{})==>{};".format(BUF_TYPE, i, name + "_high")
                        self.Text += "BUF_READ({},{})==>{};".format(BUF_TYPE, i + 1, name + "_low")
        else:
            self.Text += "'DOC_NULL' \n"
        return self.Text


class SlaveType:
    def __init__(self, slave_type_index):
        self.slave_type_index = slave_type_index

    def slave_distinguish(self):
        data_type_input = ""
        data_index_type_input = ""
        data_type_output = ""
        data_index_type_output = ""
        axis_data_index_type = None
        SlavesType = ["模拟量设备", "数字量设备", "伺服控制器", "一般设备"]
        if self.slave_type_index == 0:
            data_type_input = "HIO_Input_Integers"
            data_index_type_input = "aino"
            data_type_output = "HIO_Output_Integers"
            data_index_type_output = "aono"
        elif self.slave_type_index == 1:
            data_type_input = "HIO_Input_Bools"
            data_index_type_input = "dino"
            data_type_output = "HIO_Output_Bools"
            data_index_type_output = "dono"
        elif self.slave_type_index == 2:
            # axno
            axis_data_index_type = "axno"
            data_type_input = "HIO_Input_Bools"
            data_index_type_input = "dino"
            data_type_output = "HIO_Output_Bools"
            data_index_type_output = "dono"

        elif self.slave_type_index == 3:
            data_type_input = "gUIBufs"
            data_index_type_input = "uino"
            data_type_output = "gUOBufs"
            data_index_type_output = "uono"

        elif self.slave_type_index == 4:  #IPC20特殊设备类型
            data_type_input = "Ecat_Slave_Inputs"
            data_index_type_input = "eno"
            data_type_output = "Ecat_Slave_Outputs"
            data_index_type_output = "eno"

        return data_type_input, data_index_type_input, data_type_output, data_index_type_output, axis_data_index_type
