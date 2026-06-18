# coding:utf-8
import copy

from PySide6 import QtWidgets
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QFileDialog,
                               QMenu, QToolBar, QMenuBar, QListWidget, QListWidgetItem,
                               QTabWidget, QTableWidget, QAbstractItemView, QTableWidgetItem, QHBoxLayout, QGridLayout,
                               QSizePolicy, QLabel, QLineEdit, QPushButton, QRadioButton, QSpacerItem, QMessageBox,
                               QComboBox, QVBoxLayout, QDialog, QHeaderView)
from PySide6.QtGui import (QAction, QIcon, QKeySequence, QPalette, QMouseEvent)
from PySide6.QtCore import (Qt, Signal)
import sys,os
sys.path.append(os.path.abspath("."))
import ui
from ethercat.parser import EtherCAT_Parser
from ethercat.generator import GenerateTXT
import pywin.debugger as dbg

def create_lineedit():
    line_edit = QLineEdit()
    # line_edit.setReadOnly(True)
    return line_edit


class GeneralWidget(QWidget):
    def __init__(self, data=None):
        super().__init__()

        self.l = QGridLayout()
        self.setLayout(self.l)
        self.combobox = QComboBox()
        self.combobox.addItems(["模拟量设备", "数字量设备", "伺服控制器", "一般设备"])
        self.label_names = ['Name', 'Vendor ID', 'Product ID', 'Type', 'Comment', 'SlavesType']
        self.lineedits = {}
        for i, label in enumerate(self.label_names):
            self.l.addWidget(QLabel(label), i, 0)
            self.lineedits[label] = create_lineedit()
            self.l.addWidget(self.lineedits[label], i, 1)
        self.l.addWidget(self.combobox, i, 1)
        self.l.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

    def read_data(self):
        data = {}
        for label in self.label_names:
            data[label] = self.lineedits[label].text()
        selected_text = self.combobox.currentText()
        SlavesType_Index = self.combobox.currentIndex()
        data['SlavesType'] = SlavesType_Index
        return data

    def load_data(self, data):
        self.lineedits["Name"].setText(data.get("slave_name"))
        self.lineedits["Vendor ID"].setText(data.get("Vendor").get("Id"))
        self.lineedits["Product ID"].setText(data.get("Vendor").get("ProductCode"))
        self.lineedits["Type"].setText(data.get("Type_name"))
        self.l.addWidget(self.combobox, 5, 1)


class DCWidget(QWidget):
    def __init__(self, data=None):
        super().__init__()

        self.l = QGridLayout()
        self.setLayout(self.l)

        self.lineedits = {}
        self.label_names = ['DCSync']
        self.combobox = QComboBox()
        self.combobox.addItems(["关闭DC", "开启DC"])
        for i, label in enumerate(self.label_names):
            self.l.addWidget(QLabel(label), i, 0)
            self.lineedits[label] = create_lineedit()
            self.l.addWidget(self.lineedits[label], i, 1)
        self.l.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

    def read_data(self):
        data = {}
        dc = False
        if self.combobox.currentIndex():
            dc = True
        data["DC"] = dc

        return data

    def load_data(self, data):
        if data:
            self.combobox.setCurrentIndex(1)
        else:
            self.combobox.setCurrentIndex(0)
        self.l.addWidget(self.combobox, 0, 1)


class StartupWidget(QWidget):
    def __init__(self, data=None):
        super().__init__()
        self.l = QHBoxLayout()
        self.setLayout(self.l)
        self.data = []

        self.table = QTableWidget()
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.setPalette(QPalette(Qt.GlobalColor.gray))
        self.l.addWidget(self.table)

        self.table.setColumnCount(6)
        self.col_names = [
            'Trans', 'Protocol', 'Index', 'SubIndex', 'Data', 'Comment'
        ]
        self.table.setHorizontalHeaderLabels(self.col_names)

    def read_data(self):
        return self.data

    def add_line(self, sdo_info):
        rc = self.table.rowCount()
        self.table.insertRow(rc)
        for i, n in enumerate(self.col_names):
            self.table.setItem(rc, i, QTableWidgetItem(sdo_info[n]))

    def load_data(self, data: dict):
        self.table.setRowCount(0)
        self.data = []
        if not data.get("Mailbox"):
            return
        for protocol in data.get("Mailbox").keys():
            if protocol == "CoE":
                protocol_CoE = data.get("Mailbox").get("CoE")
                for InitCmd_node in protocol_CoE:
                    if InitCmd_node == "InitCmd":
                        InitCmd_list = protocol_CoE.get("InitCmd")
                        for InitCmd in InitCmd_list:
                            if isinstance(InitCmd.get("Data"), dict):
                                Data = InitCmd.get("Data").get("#text")
                            else:
                                Data = InitCmd.get("Data")
                            cmd = {
                                'Trans': InitCmd.get("Transition"),
                                'Protocol': protocol,
                                'Index': InitCmd.get("Index").replace("#", "0"),
                                'SubIndex': hex(int(InitCmd.get("SubIndex"))),
                                'Data': Data,
                                'Comment': InitCmd.get("Comment")
                            }
                            self.data.append(cmd)
                            self.add_line(cmd)


class SlotsWidget(QWidget):
    SLOTS_HEADERS = ["Slot", "Module", "Index", "SubIndex"]
    LOADED_SLOTS_HEADERS = ['Module', "Index", "SubIndex", 'Description']

    def __init__(self, pdo_widget):
        super().__init__()
        self.setWindowTitle("左右表格示例")
        self.resize(800, 400)
        self.slot = ""
        self.pdo = ''
        # 初始化表格列配置
        self.columns_right = ["Slot", "Module", "ModuleIndex"]  # 定义多列

        self.columns_left = ["Module", "ModuleIndex", "Description"]  # 定义多列
        # 主布局
        main_layout = QHBoxLayout()

        # 左侧表格区域
        left_layout = QVBoxLayout()
        left_label = QLabel("已选选项")
        self.left_table = self._create_table(self.columns_right)
        left_layout.addWidget(self.left_table)
        self.pdo_widget = pdo_widget
        # 中间按钮区域
        btn_layout = QVBoxLayout()

        self.add_btn = QPushButton("<< 添加")
        self.remove_btn = QPushButton(">> 移除")
        btn_layout.addStretch()
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.remove_btn)

        btn_layout.addStretch()

        # 右侧表格区域
        right_layout = QVBoxLayout()
        right_label = QLabel("可用选项")
        self.right_table = self._create_table(self.columns_left)
        right_layout.addWidget(self.right_table)

        # 组合布局
        main_layout.addLayout(left_layout, 45)
        main_layout.addLayout(btn_layout, 10)
        main_layout.addLayout(right_layout, 45)
        self.setLayout(main_layout)

        # 信号连接
        self.add_btn.clicked.connect(self.add_left)
        self.remove_btn.clicked.connect(self.move_left)

    def _create_table(self, columns):
        """创建统一风格的表格"""
        table = QTableWidget()
        table.setColumnCount(len(columns))  # 设置列数
        table.setHorizontalHeaderLabels(columns)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)  # 整行选择[7](@ref)
        table.setEditTriggers(QTableWidget.NoEditTriggers)  # 禁止编辑[8](@ref)
        table.setColumnWidth(0, 60)  # 名称列宽200px
        table.setColumnWidth(1, 60)  # 状态列宽100px
        table.setColumnWidth(2, 80)  # 优先级列宽80px
        return table

    def move_left(self):
        """将左侧选中行移动到右侧"""
        selected_rows = set(item.row() for item in self.left_table.selectedItems())
        for row in sorted(selected_rows, reverse=True):
            # 删除左侧数据
            self.left_table.setItem(row, 1, QTableWidgetItem(""))
            self.left_table.setItem(row, 2, QTableWidgetItem(""))
            # self.left_table.removeRow(row)
            # self._add_row_to_table(self.right_table, row_data)

        self._get_left_table_data()

    def add_left(self):
        """将右侧选中行移动到左侧"""
        selected_rows = set(item.row() for item in self.right_table.selectedItems())
        for row in sorted(selected_rows, reverse=True):
            row_data = []
            for col in range(self.right_table.columnCount() - 1):
                row_data.append(self.right_table.item(row, col).text())
            # 删除右侧行并添加到右侧
            # self.right_table.removeRow(row)
            self._add_row_to_table(self.left_table, row_data)
        self._get_left_table_data()

    def _add_row_to_table(self, table, row_data):
        """向指定表格添加行"""
        row_idx = table.rowCount()
        for row in range(row_idx):
            cell_item = self.left_table.item(row, 1)
            if cell_item is None or cell_item.text() == "":
                for col_idx, value in enumerate(row_data):
                    item = QTableWidgetItem(value)
                    table.setItem(row, col_idx + 1, item)
                break

    def _get_left_table_data(self):
        left_table_data = []
        row_idx = self.left_table.rowCount()
        for row in range(row_idx):
            cell_item = self.left_table.item(row, 1)
            if cell_item is not None and cell_item.text() != "":
                left_table_row = {
                    "slot": self.left_table.item(row, 0).text(),
                    'Module': self.left_table.item(row, 1).text(),
                    'ModuleIdent': self.left_table.item(row, 2).text(),
                }
                left_table_data.append(left_table_row)
        if not left_table_data:
            # 实际使用时可将print替换为日志记录
            print("Warning: left_table_data is empty! No data to process.")
            return  # 直接返回不再执行后续操作
        self._add_data_to_slot(left_table_data)

    def _add_data_to_slot(self, left_table_data):
        def process_pdo(pdo_config, slot_offset, is_rxpdo):
            if not pdo_config:
                return None

            # 创建PDO的深拷贝避免修改原始数据
            new_pdo = copy.deepcopy(pdo_config)

            # 处理PDO索引
            index_attr = new_pdo["Index"]
            if index_attr.get("@DependOnSlot") in ("1", "True"):
                #dbg.set_trace()
                base_index = int(index_attr["#text"].replace("#", "0"), 0)
                new_index = base_index + slot_offset
                new_pdo["Index"] = hex(new_index)
                np = new_pdo["Name"]
                if type(np) is str:
                    new_pdo["Name"] = np
                else:
                    new_pdo["Name"] = ["#text"]  # 扁平化Name结构

            # 处理PDO条目
            entries = new_pdo.get("Entry", [])
            if not isinstance(entries, list):
                entries = [entries]

            processed_entries = []
            entry_offset = slot_offset * ENTRY_OFFSET_MULTIPLIER  # 16倍偏移

            for entry in entries:
                index_cfg = entry["Index"]
                if isinstance(index_cfg, dict):
                    if index_cfg.get("@DependOnSlot", " ") in ("1", "True"):
                        base_entry_idx = int(index_cfg["#text"].replace("#", "0"), 0)
                        new_idx = base_entry_idx + entry_offset
                        entry["Index"] = hex(new_idx)
                        ena = entry["Name"]
                        if type(ena) is str:
                            entry["Name"] = ena
                        else:
                            entry["Name"] = ["#text"]  # 扁平化Name结构
                    processed_entries.append(entry)

            new_pdo["Entry"] = processed_entries
            return new_pdo

        # 常量定义
        ENTRY_OFFSET_MULTIPLIER = 16
        slot_rxpdo = copy.deepcopy(self.pdo.get("RxPdo", []))
        slot_txpdo = copy.deepcopy(self.pdo.get("TxPdo", []))

        # 创建模块类型到模块配置的映射
        module_map = {
            mod["Type"]["@ModuleIdent"]: mod
            for mod in self.slot["Modules"]["Module"]
        }

        # 处理每个插槽
        for slot_idx, slot_data in enumerate(left_table_data):
            module_ident = slot_data["ModuleIdent"]
            if module_ident not in module_map:
                continue

            mod_config = module_map[module_ident]

            # 处理RxPDO
            if "RxPdo" in mod_config:
                if rx_pdo := process_pdo(mod_config["RxPdo"], slot_idx, True):
                    slot_rxpdo.append(rx_pdo)

            # 处理TxPDO
            if "TxPdo" in mod_config:
                if tx_pdo := process_pdo(mod_config["TxPdo"], slot_idx, False):
                    slot_txpdo.append(tx_pdo)

        # 更新PDO控件
        slot_pdo = {"RxPdo": slot_rxpdo, "TxPdo": slot_txpdo}
        self.pdo_widget.load_pdo(slot_pdo)

    def load_slots(self, slot, pdo):

        if not slot:
            return
        else:
            self.left_table.setRowCount(0)
            self.right_table.setRowCount(0)
        self.slot = slot
        self.pdo = pdo

        # 确保即使slot.get("Slots")返回None，我们也用空字典代替
        slot_info = slot.get("Slots", {}) or {}
        # 然后从slot_info中取"Slot"，如果取不到则用空字典
        slot_info = slot_info.get("Slot", {}) or {}  # 这里确保slot_info至少是字典
        if not slot_info:
            return

        name = slot_info.get("Name", "")
        max_instances = int(slot_info.get("@MaxInstances", 0))
        default_ident = None

        module_idents = slot_info.get("ModuleIdent", [])
        if isinstance(module_idents, list):
            for ident in module_idents:
                if ident.get("@Default") == "1":
                    default_ident = ident.get("#text")
                    break
        elif isinstance(module_idents, dict) and module_idents.get("@Default") == "1":
            default_ident = module_idents.get("#text")

        modules = []
        default_module_name = ""
        
        modules_data = slot.get("Modules", {}).get("Module", [])
        if isinstance(modules_data, str):
            modules_data = []
        elif not isinstance(modules_data, list):
            modules_data = [modules_data] if modules_data else []
        
        for module in modules_data:
            if not isinstance(module, dict):
                continue
            mod_type = module.get("Type", {})
            mn = module.get("Name", {})
            if type(mn) is str:
              mod_name = mn
            else:
              mod_name = mn.get("#text", "")

            module_data = {
                "Module": mod_type.get("#text", "") if isinstance(mod_type, dict) else "",
                "ModuleIdent": mod_type.get("@ModuleIdent", "") if isinstance(mod_type, dict) else "",
                "Description": mod_name
            }
            modules.append(module_data)

            if module_data["ModuleIdent"] == default_ident:
                default_module_name = module_data["Module"]

        slots = []
        for _ in range(max_instances):
            slots.append({
                "slot": name,
                "Module": default_module_name or "",
                "ModuleIdent": default_ident or ""
            })

        self.add_load_modules(modules)
        self.add_load_slots(slots)

    def add_load_modules(self, Modules):
        self.right_table.setRowCount(len(Modules))
        for row_idx, row_data in enumerate(Modules):
            for col_idx, value in enumerate(row_data.values()):
                item = QTableWidgetItem(value)
                self.right_table.setItem(row_idx, col_idx, item)

    def add_load_slots(self, slots):
        self.left_table.setRowCount(len(slots))
        for row_idx, row_data in enumerate(slots):
            for col_idx, value in enumerate(row_data.values()):
                item = QTableWidgetItem(value)
                self.left_table.setItem(row_idx, col_idx, item)

    def init_slota_table(self):
        self.slots_table.clear()
        self.slots_table_name = ["Slot", "Module", "Index", "SubIndex"]

    def init_slots_loaded_table(self):
        self.slots_loaded_table.clear()
        self.slots_loaded_table_name = ["Slot", "Module", "Index", "SubIndex"]


class PDOWidget(QWidget):
    def __init__(self, data=None):
        super().__init__()
        self.pdo_to_sm = {}  # 存储PDO到SyncManager的映射 {pdo_index: sm_index}
        self.setup_ui()
        self.setup_signals()
        self.init_row = 0

        self.btn_add_pdo = QPushButton("添加PDO")
        self.l.addWidget(self.btn_add_pdo, 0, 1, alignment=Qt.AlignRight)  # 放在PDO List标题旁

    def setup_ui(self):
        """初始化UI布局和组件"""
        self.l = QGridLayout()
        self.setLayout(self.l)

        # 创建组件
        self.table_sm = self.create_table()
        self.table_pdo_list = self.create_table()
        self.list_pdo_assign = QListWidget()
        self.table_pdo_content = self.create_table()

        # 添加组件到布局
        self.l.addWidget(QLabel("Sync Manager"), 0, 0)
        self.l.addWidget(QLabel("PDO List"), 0, 1)
        self.l.addWidget(self.table_sm, 1, 0)
        self.l.addWidget(self.table_pdo_list, 1, 1)

        self.label_pdo_assign = QLabel("PDO Assignment(SM S)")
        self.l.addWidget(self.label_pdo_assign, 2, 0)

        self.label_pdo_content = QLabel("PDO Content(S-0024)")
        self.l.addWidget(self.label_pdo_content, 2, 1)

        self.l.addWidget(self.list_pdo_assign, 3, 0)
        self.l.addWidget(self.table_pdo_content, 3, 1)

        # 设置伸缩因子
        self.l.setRowStretch(1, 1)
        self.l.setRowStretch(3, 1)
        self.l.setColumnStretch(0, 1)
        self.l.setColumnStretch(1, 2)

        # 初始化表格
        self.init_table_sm()
        self.init_table_pdo_list()
        self.init_table_pdo_content()

    def create_table(self):
        """创建并初始化表格的基本属性"""
        table = QTableWidget()
        table.verticalHeader().setVisible(False)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.setAlternatingRowColors(True)
        table.setPalette(QPalette(Qt.GlobalColor.gray))
        return table

    def setup_signals(self):
        """连接信号与槽函数"""
        self.table_sm.itemSelectionChanged.connect(self.update_list_pdo_assign)
        self.table_pdo_list.itemSelectionChanged.connect(self.on_pdo_content_update)
        self.list_pdo_assign.itemClicked.connect(self.on_list_item_clicked)
        # self.table_pdo_list.itemSelectionChanged.connect(self.on_pdo_content_update)

    def init_table_pdo_list(self):
        """初始化PDO列表表格"""
        headers = ["Index", "Size", "Name", "Flags", "SM", "SU", "PDOType"]
        self.table_pdo_list.setColumnCount(len(headers))
        self.table_pdo_list.setHorizontalHeaderLabels(headers)
        self.set_column_widths(self.table_pdo_list, [60, 40, 80, 40, 60, 60, 80])

    def init_table_pdo_content(self):
        """初始化PDO内容表格"""
        headers = ['Index', "SubIndex", "Size", 'Offs', 'Name', 'Type', 'Default(hex)']
        self.table_pdo_content.setColumnCount(len(headers))
        self.table_pdo_content.setHorizontalHeaderLabels(headers)
        self.set_column_widths(self.table_pdo_content, [60, 70, 50, 50, 80, 80, 120])

    def init_table_sm(self):
        """初始化同步管理器表格"""
        headers = ['SM', 'Size', 'Type', 'ControlByte']
        self.table_sm.setColumnCount(len(headers))
        self.table_sm.setHorizontalHeaderLabels(headers)
        self.set_column_widths(self.table_sm, [30, 40, 80, 80])

    def set_column_widths(self, table, widths):
        """设置表格列宽"""
        for col, width in enumerate(widths):
            table.setColumnWidth(col, width)
    def load_pdo(self, pdo):
        """加载PDO数据"""
        self.table_pdo_list.setRowCount(0)
        self.pdo = pdo
        self.pdo_to_sm.clear()          # 清空旧映射

        for pdo_type in ['RxPdo', 'TxPdo']:
            for info in pdo[pdo_type]:
                # 1. 先取 Index，可能是 dict 也可能是 str
                idx_raw = info['Index']
                if isinstance(idx_raw, dict):          # 带 @DependOnSlot 的情况
                    pdo_index = idx_raw['#text']       # 取出真正的 "#x1A00"
                else:
                    pdo_index = idx_raw                # 已经是字符串

                # 2. 计算大小
                try:
                    size = int(self.calculate_pdo_size(info['Entry'])) / 8.0
                except Exception:
                    size = 0

                # 3. 填充表格并记录映射
                pdo_info = {
                    'Index': pdo_index,
                    'Size': size,
                    'Name': info['Name'],
                    'Flags': '',
                    'SM': info.get('@Sm', ''),
                    'SU': info.get('@Su', 0),
                    'PDOType': pdo_type
                }
                self.pdo_to_sm[pdo_index] = pdo_info['SM']   # 现在 key 一定是 str
                self.add_table_row(self.table_pdo_list, list(pdo_info.values()))

        self.update_sm_size()
        self.update_list_pdo_assign()            

    # ------ 数据加载函数 ------
    '''def load_pdo(self, pdo):
        """加载PDO数据"""
        self.table_pdo_list.setRowCount(0)
        self.pdo = pdo
        self.pdo_to_sm.clear()

        for pdo_type in ['RxPdo', "TxPdo"]:
            for info in pdo[pdo_type]:
                if 0:#pdo_type == 'TxPdo':
                    dbg.set_trace()
                try:
                 size = int(self.calculate_pdo_size(info["Entry"])) / 8.0
                except:
                 pass
                pdo_info = {
                    'Index': info["Index"],
                    'Size': size,
                    'Name': info["Name"],
                    'Flags': '',
                    "SM": info.get("@Sm", ""),
                    "SU": info.get("@Su", 0),
                    "PDOType": pdo_type
                }
                self.pdo_to_sm[info["Index"]] = pdo_info['SM']
                self.add_table_row(self.table_pdo_list, list(pdo_info.values()))

        self.update_sm_size()
        self.update_list_pdo_assign()'''

    def calculate_pdo_size(self, entries):
        """计算PDO的总大小（位）"""
        return sum(int(entry['BitLen']) for entry in entries)

    def load_sm(self, sm: dict):
        """加载同步管理器数据"""
        self.table_sm.setRowCount(0)
        self.sm = sm
        for i, info in enumerate(sm['Sm']):
            sm_info = [
                str(i),
                int(info["@DefaultSize"], 16),
                info["#text"],
                info["@ControlByte"],
            ]
            self.add_table_row(self.table_sm, sm_info)

    def add_table_row(self, table, data):
        """添加一行数据到表格"""
        row = table.rowCount()
        table.insertRow(row)
        for col, value in enumerate(data):
            table.setItem(row, col, QTableWidgetItem(str(value)))

    def update_sm_size(self):
        """更新同步管理器的大小"""
        sm_sizes = {"2": 0, "3": 0}

        for row in range(self.table_pdo_list.rowCount()):
            sm_index = self.table_pdo_list.item(row, 4).text()
            size = self.table_pdo_list.item(row, 1).text()

            if sm_index in sm_sizes:
                sm_sizes[sm_index] += int(float(size))

        # 更新SM表格中的大小
        for sm, size in sm_sizes.items():
            target_row = int(sm)  # SM2->索引2，SM3->索引3
            if 0 <= target_row < self.table_sm.rowCount():
                self.table_sm.setItem(target_row, 1, QTableWidgetItem(str(size)))

    def update_list_pdo_assign(self):
        """更新PDO分配列表"""
        if not self.table_sm.selectedItems():
            return

        sm_index = self.table_sm.selectedItems()[0].text()
        self.label_pdo_assign.setText(f"PDO Assignment(SM {sm_index})")

        # 只处理SM2和SM3
        sm_mapping = {"2": "RxPdo", "3": "TxPdo"}
        if sm_index not in sm_mapping:
            self.list_pdo_assign.clear()
            return

        self.populate_pdo_list(sm_mapping[sm_index], sm_index)

    def populate_pdo_list(self, pdo_type, sm_index):
        """填充指定类型的PDO列表"""
        self.list_pdo_assign.clear()
        item_dict = {}
        selected_pdos = []

        # 添加所有PDO项
        for pdo_info in self.pdo[pdo_type]:
            pdo_index = pdo_info["Index"]
            item = QListWidgetItem(pdo_index, self.list_pdo_assign)
            item.setCheckState(
                Qt.CheckState.Checked
                if self.pdo_to_sm.get(pdo_index) == sm_index
                else Qt.CheckState.Unchecked
            )
            item_dict[pdo_index] = item

        # 标记排除的PDO项
        for pdo_info in self.pdo[pdo_type]:
            current_item = item_dict[pdo_info["Index"]]
            exclusions = pdo_info.get('Exclude', [])

            # 如果有选中的排除项，禁用当前项
            if any(sel in exclusions for sel in selected_pdos):
                current_item.setFlags(current_item.flags() & ~Qt.ItemFlag.ItemIsUserCheckable)

    # ------ 事件处理函数 ------
    def on_pdo_content_update(self):
        """更新PDO内容表格"""
        if not self.table_pdo_list.selectedItems():
            return

        pdo_index = self.table_pdo_list.selectedItems()[0].text()
        self.label_pdo_content.setText(f"PDO Content({pdo_index})")
        self.table_pdo_content.setRowCount(0)

        # 查找匹配的PDO
        for pdo_type in ['RxPdo', 'TxPdo']:
            for info in self.pdo[pdo_type]:
                if info["Index"] == pdo_index:
                    self.populate_pdo_content(info['Entry'])
                    return

    def populate_pdo_content(self, entries):
        """填充PDO内容表格"""
        offset = 0.0
        for entry in entries:
            size_bits = int(entry["BitLen"])
            size_bytes = size_bits / 8.0
            pdo_content = [
                entry["Index"],
                entry["SubIndex"],
                size_bytes,
                offset,
                entry.get("Name", ""),
                entry.get("DataType", ""),
                ""
            ]
            self.add_table_row(self.table_pdo_content, pdo_content)
            offset += size_bytes

    def on_list_item_clicked(self, item):
        """处理PDO分配项的点击事件"""
        if not item.flags() & Qt.ItemFlag.ItemIsUserCheckable:
            return  # 排除项不可修改

        pdo_index = item.text()
        current_sm = self.table_sm.item(self.table_sm.currentRow(), 0).text()
        current_state = item.checkState()

        # 切换选中状态并更新映射
        new_state = Qt.CheckState.Checked if current_state == Qt.CheckState.Unchecked else Qt.CheckState.Unchecked
        item.setCheckState(new_state)
        self.pdo_to_sm[pdo_index] = current_sm if new_state == Qt.CheckState.Checked else ''

        # 同步更新PDO列表
        self.update_pdo_list_sm(pdo_index, self.pdo_to_sm[pdo_index])
        self.update_list_pdo_assign()
        self.update_sm_size()

    def update_pdo_list_sm(self, pdo_index, sm_value):
        """在PDO列表中更新指定PDO的SM值"""
        for row in range(self.table_pdo_list.rowCount()):
            if self.table_pdo_list.item(row, 0).text() == pdo_index:
                self.table_pdo_list.item(row, 4).setText(sm_value)
                break

    # ------ 数据读取函数 (需要根据实际需求完善) ------
    def read_data(self):
        """从界面读取数据 (需要根据实际业务逻辑完善)"""
        data = {'sm': [], 'pdo': []}

        # 读取SM数据
        for row in range(self.table_sm.rowCount()):
            sm_data = {
                k: self.table_sm.item(row, i).text()
                for i, k in enumerate(['SM', 'Size', 'Type', 'ControlByte'])
            }
            data['sm'].append(sm_data)

        # 读取PDO数据
        for row in range(self.table_pdo_list.rowCount()):
            pdo_index = self.table_pdo_list.item(row, 0).text()
            pdo_sm = str(self.table_pdo_list.item(row, 4).text())
            if pdo_sm in ["0", "1", "2", "3"]:
                pdo_data = {
                    'Index': pdo_index,
                    'Size': int(float(self.table_pdo_list.item(row, 1).text())) * 8,
                    'Name': self.table_pdo_list.item(row, 2).text(),
                    'Flags': self.table_pdo_list.item(row, 3).text(),
                    'SM': self.table_pdo_list.item(row, 4).text(),
                    'SU': self.table_pdo_list.item(row, 5).text(),
                    'PDOType': self.table_pdo_list.item(row, 6).text(),
                    'Content': self.get_pdo_content(pdo_index)
                }
                data['pdo'].append(pdo_data)

        return data

    def add_pdo(self, pdo_data):
        """添加新的PDO行"""
        row = self.table_pdo_list.rowCount()
        self.table_pdo_list.insertRow(row)

        # 按表头顺序填充数据
        headers = ["Index", "Size", "Name", "Flags", "SM", "SU", "PDOType"]
        for col, header in enumerate(headers):
            value = pdo_data.get(header, "")
            item = QTableWidgetItem(str(value))

            # 设置可编辑标志
            if header in ["Index", "Size", "Name"]:
                item.setFlags(item.flags() | Qt.ItemIsEditable)

            self.table_pdo_list.setItem(row, col, item)

        # 更新SM大小统计
        self.update_sm_size()

    def remove_pdo(self):
        """删除选中的PDO行"""
        selected_rows = set(item.row() for item in self.table_pdo_list.selectedItems())
        for row in sorted(selected_rows, reverse=True):
            # 获取PDO索引值
            pdo_index = self.table_pdo_list.item(row, 0).text()

            # 从列表中移除
            self.table_pdo_list.removeRow(row)

            # 从映射中移除
            if pdo_index in self.pdo_to_sm:
                del self.pdo_to_sm[pdo_index]

        # 更新SM大小统计
        self.update_sm_size()

    def get_pdo_content(self, pdo_index):
        content = []
        # 查找匹配的PDO
        for pdo_type in ['RxPdo', 'TxPdo']:
            for info in self.pdo[pdo_type]:
                if info["Index"] == pdo_index:
                    offset = 0.0
                    for entry in info['Entry']:
                        size_bits = int(entry["BitLen"])
                        pdo_content = {
                            'Index': entry["Index"],
                            'SubIndex': entry["SubIndex"],
                            'Size': size_bits,
                            "Offs": offset,
                            'Name': entry.get("Name", ""),
                            'Type': entry.get("DataType", ""),
                            "Default(hex)": ""
                        }
                        content.append(pdo_content)
        return content


class DetailDialog(QDialog):
    data_selected = Signal(dict)

    def __init__(self, device_names):
        super().__init__()
        self.setAttribute(Qt.WA_TranslucentBackground, False)  # 硬件加速优化
        self.setWindowTitle("设备名称列表")
        self.resize(800, 300)  # 替代setGeometry更灵活

        # 表格优化
        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["设备名称", "设备版本号"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)  # 自动拉伸列宽
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)  # 禁止编辑

        # 按钮优化
        self.button = QPushButton("确定")
        self.button.clicked.connect(self.on_button_click, type=Qt.DirectConnection)

        # 布局优化
        layout = QVBoxLayout()
        layout.addWidget(self.table)
        layout.addWidget(self.button, alignment=Qt.AlignRight)
        self.setLayout(layout)

        self.load_data(device_names)  # 加载数据

    def load_data(self, data_list):
        """批量加载数据减少刷新"""
        self.table.setUpdatesEnabled(False)
        self.table.setRowCount(len(data_list))
        for row, slave in enumerate(data_list):
            # name = QTableWidgetItem(slave.get("Name"))
            # RevisionNo = QTableWidgetItem(name.get("RevisionNo"))
            self.table.setItem(row, 0, QTableWidgetItem(slave.get("Name")))
            self.table.setItem(row, 1, QTableWidgetItem(slave.get("RevisionNo")))
        self.table.setUpdatesEnabled(True)

    def on_button_click(self):
        """优化选择逻辑"""
        if selected := self.table.selectionModel().selectedRows():
            row = selected[0].row()
            self.data_selected.emit({
                "row": row,
                "name": self.table.item(row, 0).text()
            })
        self.accept()

    def closeEvent(self, event):
        """资源释放"""
        self.table.clearContents()
        self.deleteLater()
        super().closeEvent(event)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.devices_row = None
        self.create_menus()
        self.create_toolbar()

        self.parser = EtherCAT_Parser("")
        self.generator = ""

        self.tabwidget = QTabWidget()
        self.setCentralWidget(self.tabwidget)

        self.general_widget = GeneralWidget()
        self.startup_widget = StartupWidget()
        self.pdo_widget = PDOWidget()
        self.dc_widget = DCWidget()
        self.slots_widget = SlotsWidget(self.pdo_widget)
        self.devices_tab = DetailDialog("")

        # 测试
        self.tabwidget.addTab(self.general_widget, '一般信息')
        self.tabwidget.addTab(self.dc_widget, 'DC')
        self.tabwidget.addTab(self.startup_widget, ' 启动SDO')
        self.tabwidget.addTab(self.pdo_widget, 'PDO-管理')
        self.tabwidget.addTab(self.slots_widget, 'Slots')

        # 绑定双击事件doubleClicked
        # self.devices_tab.cellDoubleClicked.connect(self.show_detail_dialog)
        # self.devices_tab.mouseDoubleClickEvent(self.show_detail_dialog)

    def create_menus(self):
        self.menu_file = self.menuBar().addMenu("&文件")
        self.open_act = QAction(QIcon(), "&打开...", self, shortcut=QKeySequence.Open, statusTip="打开Xml文件",
                                triggered=self.on_open)

        self.generate_act = QAction(QIcon(), "&生成...", self, statusTip="生成代码",
                                    triggered=self.on_generate)
        self.menu_file.addAction(self.open_act)
        self.menu_file.addAction(self.generate_act)

    def create_toolbar(self):
        self.toolbar = QToolBar()
        self.addToolBar(self.toolbar)
        self.toolbar.addAction(self.open_act)
        self.toolbar.addAction(self.generate_act)

    def openFileDialog(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "选择文件", "", "All Files (*.xml);;Xml Files (*.xml)")
        return file_name

    def on_open(self):
        ...
        # 调用xml加载函数
        # 生成三个控件
        file_name = self.openFileDialog()
        # file_name = r"E:\oAo\Coding\python\projects\ethercat-adaptor\test_files\TSVB_EA_V1.8_20200908.xml"
        if file_name:
            self.parser.xml_path = file_name
            valid_dict = self.parser.XML_Schema_Definition()
            valid_dict['valid'] = True
            if not valid_dict['valid']:
                err_str = ""
                for error in valid_dict['errors']:
                    err_str += f"第{error['error_line']}行:{error['error_message']}"
                QMessageBox.warning(self, f"XSD验证失败,文件{file_name}不符合EtherCAT标准", err_str)
            else:
                plural_Device, Device_slave = EtherCAT_Parser(file_name).show_slavesname()
                if plural_Device:
                    self.devices_tab.Device_slave_name = Device_slave
                    self.devices_tab.load_data(Device_slave)
                    self.devices_tab.show()
                    # 创建对话框实例
                    self.devices_tab.data_selected.connect(self.handle_data_selected)
                    self.devices_tab.exec()  # 模态显示对话框
                    print(f"选中的行: {int(self.devices_row)}")
                    general, startup, sm, pdo, slot, dc, CoEOnline = self.parser.xml_para(int(self.devices_row))
                else:
                    general, startup, sm, pdo, slot, dc, CoEOnline = self.parser.xml_para(0)
                self.general_widget.load_data(general)
                self.startup_widget.load_data(startup)
                self.pdo_widget.load_sm(sm)
                self.pdo_widget.load_pdo(pdo)
                self.dc_widget.load_data(dc)
                self.slots_widget.load_slots(slot, pdo)

    def handle_data_selected(self, data: dict):
        """处理对话框返回的数据"""
        row = data["row"]
        name = data["name"]
        print(f"选中的行: {row}, 设备名称: {name}")
        # 其他业务逻辑：更新表格、存储数据等
        self.devices_row = row

    def openDirDialog(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Select Folder", "", QFileDialog.ShowDirsOnly)
        return folder_path

    def on_generate(self):
        dir_path = self.openDirDialog()
        # 调用生成函数
        generator = GenerateTXT(filenameURL=dir_path)
        info = {}
        info['general'] = self.general_widget.read_data()
        info['dc'] = self.dc_widget.read_data()
        info['pdo'] = self.pdo_widget.read_data()
        info['startup'] = self.startup_widget.read_data()
        generator.generate(info)

    def load_device_from_cli(self, xml_file, device_name):
        """从命令行参数加载设备"""
        import os
        if not os.path.exists(xml_file):
            print(f"错误: 文件不存在: {xml_file}")
            return False
        
        self.parser.xml_path = xml_file
        valid_dict = self.parser.XML_Schema_Definition()
        valid_dict['valid'] = True
        if not valid_dict['valid']:
            err_str = ""
            for error in valid_dict['errors']:
                err_str += f"第{error['error_line']}行:{error['error_message']}"
            print(f"XSD验证失败: {err_str}")
            return False
        
        parser2 = EtherCAT_Parser(xml_file)
        plural_Device, Device_slave = parser2.show_slavesname()
        
        device_index = None
        for idx, slave in enumerate(Device_slave):
            full_name = slave.get("Name", "")
            if full_name.lower() == device_name.lower() or full_name.lower().startswith(device_name.lower() + " "):
                device_index = idx
                print(f"已加载设备: {full_name}")
                break
        
        if device_index is None:
            print(f"错误: 未找到设备 {device_name}")
            return False
        
        general, startup, sm, pdo, slot, dc, CoEOnline = self.parser.xml_para(device_index)
        self.general_widget.load_data(general)
        self.startup_widget.load_data(startup)
        self.pdo_widget.load_sm(sm)
        self.pdo_widget.load_pdo(pdo)
        self.dc_widget.load_data(dc)
        self.slots_widget.load_slots(slot, pdo)
        
        self.setWindowTitle(f"EtherCAT适配器 - {device_name} ({xml_file})")
        return True


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) >= 3:
        xml_file = sys.argv[1]
        device_name = sys.argv[2]
        
        app = QApplication()
        w = MainWindow()
        w.resize(800, 600)
        
        if w.load_device_from_cli(xml_file, device_name):
            w.show()
            app.exec()
        else:
            print(f"加载设备失败: {device_name}")
            sys.exit(1)
    else:
        app = QApplication()
        w = MainWindow()
        w.resize(800, 600)
        w.show()
        app.exec()
