#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
饥荒联机版矿物模组制作工具
Don't Starve Together Mineral Mod Generator

作者信息 / Author Information:
版权归橙小幸所有 / Copyright © 橙小幸
B站 / Bilibili: https://space.bilibili.com/389114232?spm_id_from=333.1007.0.0
GitHub: https://github.com/Orangeluck888
禁止盗用 / Unauthorized use is prohibited
QQ群 1042944194 欢迎加入
"""

import os
import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from typing import Dict, List, Optional, Tuple
import shutil
import subprocess


class MineralModGenerator:
    """饥荒联机版矿物模组生成器"""
    
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("饥荒联机版矿物模组制作工具 - by 橙小幸")
        self.window.geometry("800x900")

        # 设置窗口图标与矿物主题外观
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            icon_path = os.path.join(base_dir, "bugs.ico")
            if os.path.exists(icon_path):
                self.window.iconbitmap(icon_path)
        except Exception:
            # 图标设置失败时忽略，避免影响程序运行
            pass

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        # 矿洞黑 + 黄金主题
        bg_color = "#111318"      # 深矿洞黑
        gold_color = "#d4af37"    # 金色

        self.window.configure(bg=bg_color)
        style.configure("Mineral.TLabelframe", background=bg_color, foreground=gold_color)
        style.configure("Mineral.TLabelframe.Label", background=bg_color, foreground=gold_color)
        style.configure("Mineral.TFrame", background=bg_color)
        style.configure("TLabel", background=bg_color, foreground=gold_color)
        style.configure("TCheckbutton", background=bg_color, foreground=gold_color)
        style.configure(
            "Mineral.TCombobox",
            fieldbackground="#151820",
            background="#151820",
            foreground=gold_color,
            arrowcolor=gold_color,
        )

        # 按钮使用金色前景，深色背景
        style.configure(
            "TButton",
            background="#1e2128",
            foreground=gold_color,
            padding=4,
        )
        style.map(
            "TButton",
            background=[("active", gold_color)],
            foreground=[("active", bg_color)],
        )
        style.configure(
            "Accent.TButton",
            background=gold_color,
            foreground=bg_color,
            padding=6,
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#f5d76e")],
            foreground=[("active", bg_color)],
        )

        # 主内容使用可滚动容器，避免窗口较小时看不到下面的内容
        self._build_scrollable_root()
        
        # 堆叠与燃料可选项配置
        self.stack_size_choices = [
            ("STACK_SIZE_SMALLITEM", "小(20)"),
            ("STACK_SIZE_MEDITEM", "中(40)"),
            ("STACK_SIZE_LARGEITEM", "大(60)"),
        ]
        self.stack_label_to_key = {label: key for key, label in self.stack_size_choices}

        self.fuel_level_choices = [
            ("TINY_FUEL", "极少"),
            ("SMALL_FUEL", "较少"),
            ("MED_FUEL", "中等"),
            ("LARGE_FUEL", "较多"),
        ]
        self.fuel_label_to_key = {label: key for key, label in self.fuel_level_choices}

        base_dir = os.path.dirname(os.path.abspath(__file__))

        # 模板目录（用于复制 modicon/mod.manifest/shaders 等基础文件）
        self.template_dir = os.path.join(base_dir, "红心矿和煤矿的矿物模板")

        # 存储矿物配置
        self.minerals: List[Dict] = []

        self.inventory_export_dir_var = tk.StringVar(value="")
        self.scml_export_dir_var = tk.StringVar(value="")
        self.anim_export_dir_var = tk.StringVar(value="")

        self.mineral_inv_tex_var = tk.StringVar(value="")
        self.mineral_inv_xml_var = tk.StringVar(value="")
        self.rock_inv_tex_var = tk.StringVar(value="")
        self.rock_inv_xml_var = tk.StringVar(value="")

        self.mineral_inv_png_var = tk.StringVar(value="")
        self.rock_inv_png_var = tk.StringVar(value="")
        self.mineral_anim_png_dir_var = tk.StringVar(value="")
        self.rock_anim_png_dir_var = tk.StringVar(value="")

        self.mineral_anim_zip_var = tk.StringVar(value="")
        self.mineral_anim_zip1_var = tk.StringVar(value="")
        self.mineral_anim_zip2_var = tk.StringVar(value="")
        self.mineral_anim_zip3_var = tk.StringVar(value="")
        self.rock_anim_zip_var = tk.StringVar(value="")
        
        self.setup_ui()

    def _build_scrollable_root(self):
        container = ttk.Frame(self.window, style="Mineral.TFrame")
        container.pack(fill="both", expand=True)

        self.main_canvas = tk.Canvas(container, bg="#111318", highlightthickness=0)
        self.main_canvas.pack(side="left", fill="both", expand=True)

        v_scroll = ttk.Scrollbar(container, orient="vertical", command=self.main_canvas.yview)
        v_scroll.pack(side="right", fill="y")
        self.main_canvas.configure(yscrollcommand=v_scroll.set)

        self.main_frame = ttk.Frame(self.main_canvas, style="Mineral.TFrame")
        self._main_window_id = self.main_canvas.create_window((0, 0), window=self.main_frame, anchor="nw")

        def _on_frame_configure(_event=None):
            self.main_canvas.configure(scrollregion=self.main_canvas.bbox("all"))

        def _on_canvas_configure(event):
            # 让内部 frame 宽度跟随 canvas
            self.main_canvas.itemconfig(self._main_window_id, width=event.width)

        self.main_frame.bind("<Configure>", _on_frame_configure)
        self.main_canvas.bind("<Configure>", _on_canvas_configure)

        # 鼠标滚轮支持（Windows）
        def _on_mousewheel(event):
            self.main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        self.main_canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
    def setup_ui(self):
        """设置用户界面"""
        root = self.main_frame

        # 模组基本信息
        mod_info_frame = ttk.LabelFrame(root, text="模组基本信息", padding=10, style="Mineral.TLabelframe")
        mod_info_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(mod_info_frame, text="模组名称:").grid(row=0, column=0, sticky="w", pady=2)
        self.mod_name = tk.Entry(mod_info_frame, width=50, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.mod_name.grid(row=0, column=1, pady=2)
        
        ttk.Label(mod_info_frame, text="作者:").grid(row=1, column=0, sticky="w", pady=2)
        self.author = tk.Entry(mod_info_frame, width=50, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.author.grid(row=1, column=1, pady=2)
        
        ttk.Label(mod_info_frame, text="版本:").grid(row=2, column=0, sticky="w", pady=2)
        self.version = tk.Entry(mod_info_frame, width=50, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.version.insert(0, "1.0")
        self.version.grid(row=2, column=1, pady=2)
        
        ttk.Label(mod_info_frame, text="描述:").grid(row=3, column=0, sticky="w", pady=2)
        self.description = tk.Text(mod_info_frame, width=50, height=3, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.description.grid(row=3, column=1, pady=2)

        # 使用提示填充右侧空白区域
        tips_text = (
            "使用提示：\n"
            "1. 先填写左侧模组信息；\n"
            "2. 再在下方添加矿物；\n"
            "3. 最后点击下方“生成模组”。"
        )
        ttk.Label(
            mod_info_frame,
            text=tips_text,
            justify="left",
            anchor="nw"
        ).grid(row=0, column=2, rowspan=4, padx=(20, 0), sticky="nw")
        
        # 矿物配置
        mineral_frame = ttk.LabelFrame(root, text="添加矿物", padding=10, style="Mineral.TLabelframe")
        mineral_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # 矿物输入区
        input_frame = ttk.Frame(mineral_frame, style="Mineral.TFrame")
        input_frame.pack(fill="x", pady=5)
        
        ttk.Label(input_frame, text="矿物ID:").grid(row=0, column=0, sticky="w", pady=2)
        self.mineral_id = tk.Entry(input_frame, width=20, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.mineral_id.grid(row=0, column=1, pady=2, padx=5)
        
        ttk.Label(input_frame, text="矿物名称:").grid(row=0, column=2, sticky="w", pady=2)
        self.mineral_name = tk.Entry(input_frame, width=20, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.mineral_name.grid(row=0, column=3, pady=2, padx=5)
        
        ttk.Label(input_frame, text="矿石ID:").grid(row=1, column=0, sticky="w", pady=2)
        self.rock_id = tk.Entry(input_frame, width=20, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.rock_id.grid(row=1, column=1, pady=2, padx=5)
        
        ttk.Label(input_frame, text="矿石名称:").grid(row=1, column=2, sticky="w", pady=2)
        self.rock_name = tk.Entry(input_frame, width=20, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.rock_name.grid(row=1, column=3, pady=2, padx=5)

        # 矿物具体作用配置
        ttk.Label(input_frame, text="食用效果(饥饿/生命/理智):").grid(row=2, column=0, sticky="w", pady=2)
        self.hunger_value = tk.Entry(input_frame, width=6, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.hunger_value.insert(0, "1")
        self.hunger_value.grid(row=2, column=1, sticky="w", pady=2, padx=(5, 0))

        self.health_value = tk.Entry(input_frame, width=6, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.health_value.insert(0, "0")
        self.health_value.grid(row=2, column=1, sticky="e", pady=2, padx=(0, 5))

        self.sanity_value = tk.Entry(input_frame, width=6, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        self.sanity_value.insert(0, "0")
        self.sanity_value.grid(row=2, column=3, sticky="w", pady=2, padx=5)

        # 其他作用与世界生成
        self.is_fuel_var = tk.BooleanVar(value=True)
        self.spawn_in_world_var = tk.BooleanVar(value=True)
        self.use_coal_template_var = tk.BooleanVar(value=False)
        self.glow_var = tk.BooleanVar(value=False)

        ttk.Checkbutton(input_frame, text="可当燃料", variable=self.is_fuel_var).grid(
            row=3, column=0, columnspan=2, sticky="w", pady=2
        )
        ttk.Checkbutton(input_frame, text="参与世界生成", variable=self.spawn_in_world_var).grid(
            row=3, column=2, columnspan=2, sticky="w", pady=2
        )

        ttk.Checkbutton(
            input_frame,
            text="使用煤矿动画模板(需要3个anim zip)",
            variable=self.use_coal_template_var,
        ).grid(row=4, column=0, columnspan=4, sticky="w", pady=2)

        ttk.Checkbutton(
            input_frame,
            text="矿物本身发光（黄金色）",
            variable=self.glow_var,
        ).grid(row=5, column=0, columnspan=4, sticky="w", pady=2)

        # 堆叠与燃料细节
        ttk.Label(input_frame, text="堆叠上限:").grid(row=6, column=0, sticky="w", pady=2)
        self.stack_size_combo = ttk.Combobox(
            input_frame,
            width=10,
            state="readonly",
            values=[label for _, label in self.stack_size_choices],
            style="Mineral.TCombobox",
        )
        self.stack_size_combo.current(1)
        self.stack_size_combo.grid(row=6, column=1, sticky="w", pady=2, padx=(5, 0))

        ttk.Label(input_frame, text="燃料强度:").grid(row=6, column=2, sticky="w", pady=2)
        self.fuel_level_combo = ttk.Combobox(
            input_frame,
            width=10,
            state="readonly",
            values=[label for _, label in self.fuel_level_choices],
            style="Mineral.TCombobox",
        )
        self.fuel_level_combo.current(2)

        self.fuel_level_combo.grid(row=6, column=3, sticky="w", pady=2, padx=(5, 0))
        
        ttk.Button(input_frame, text="添加矿物", command=self.add_mineral).grid(row=7, column=0, columnspan=4, pady=10)

        # PNG 导入项放到主输入区，跟其他选项排在一起
        ttk.Label(input_frame, text="矿物物品栏PNG:").grid(row=8, column=0, sticky="w", pady=2)
        tk.Entry(input_frame, width=38, textvariable=self.mineral_inv_png_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=8, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(input_frame, text="选择", command=lambda: self._choose_file_to_var(self.mineral_inv_png_var, [("PNG files", "*.png"), ("All files", "*.*")])).grid(row=8, column=2, padx=5)

        ttk.Label(input_frame, text="矿石物品栏PNG:").grid(row=8, column=3, sticky="w", pady=2)
        tk.Entry(input_frame, width=38, textvariable=self.rock_inv_png_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=8, column=4, sticky="w", pady=2, padx=5)
        ttk.Button(input_frame, text="选择", command=lambda: self._choose_file_to_var(self.rock_inv_png_var, [("PNG files", "*.png"), ("All files", "*.*")])).grid(row=8, column=5, padx=5)

        ttk.Label(input_frame, text="矿物动画PNG目录:").grid(row=9, column=0, sticky="w", pady=2)
        tk.Entry(input_frame, width=38, textvariable=self.mineral_anim_png_dir_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=9, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(input_frame, text="选择", command=lambda: self._choose_dir_to_var(self.mineral_anim_png_dir_var)).grid(row=9, column=2, padx=5)

        ttk.Label(input_frame, text="矿石动画PNG目录:").grid(row=9, column=3, sticky="w", pady=2)
        tk.Entry(input_frame, width=38, textvariable=self.rock_anim_png_dir_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=9, column=4, sticky="w", pady=2, padx=5)
        ttk.Button(input_frame, text="选择", command=lambda: self._choose_dir_to_var(self.rock_anim_png_dir_var)).grid(row=9, column=5, padx=5)

        assets_input = ttk.LabelFrame(mineral_frame, text="单个矿物资源导入(可选)", padding=10, style="Mineral.TLabelframe")
        assets_input.pack(fill="x", pady=(0, 8))

        ttk.Label(assets_input, text="矿物物品栏(tex):").grid(row=0, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_inv_tex_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=0, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_inv_tex_var, [("TEX files", "*.tex"), ("All files", "*.*")])).grid(row=0, column=2, padx=5)

        ttk.Label(assets_input, text="矿物物品栏(xml):").grid(row=1, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_inv_xml_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=1, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_inv_xml_var, [("XML files", "*.xml"), ("All files", "*.*")])).grid(row=1, column=2, padx=5)

        ttk.Label(assets_input, text="矿石物品栏(tex):").grid(row=2, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.rock_inv_tex_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=2, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.rock_inv_tex_var, [("TEX files", "*.tex"), ("All files", "*.*")])).grid(row=2, column=2, padx=5)

        ttk.Label(assets_input, text="矿石物品栏(xml):").grid(row=3, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.rock_inv_xml_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=3, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.rock_inv_xml_var, [("XML files", "*.xml"), ("All files", "*.*")])).grid(row=3, column=2, padx=5)

        ttk.Label(assets_input, text="矿物动画(zip):").grid(row=4, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_anim_zip_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=4, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_anim_zip_var, [("ZIP files", "*.zip"), ("All files", "*.*")])).grid(row=4, column=2, padx=5)

        ttk.Label(assets_input, text="煤矿模板zip_1:").grid(row=5, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_anim_zip1_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=5, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_anim_zip1_var, [("ZIP files", "*.zip"), ("All files", "*.*")])).grid(row=5, column=2, padx=5)

        ttk.Label(assets_input, text="煤矿模板zip_2:").grid(row=6, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_anim_zip2_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=6, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_anim_zip2_var, [("ZIP files", "*.zip"), ("All files", "*.*")])).grid(row=6, column=2, padx=5)

        ttk.Label(assets_input, text="煤矿模板zip_3:").grid(row=7, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.mineral_anim_zip3_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=7, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.mineral_anim_zip3_var, [("ZIP files", "*.zip"), ("All files", "*.*")])).grid(row=7, column=2, padx=5)

        ttk.Label(assets_input, text="矿石动画(zip):").grid(row=8, column=0, sticky="w", pady=2)
        tk.Entry(assets_input, width=55, textvariable=self.rock_anim_zip_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat").grid(row=8, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_input, text="选择", command=lambda: self._choose_file_to_var(self.rock_anim_zip_var, [("ZIP files", "*.zip"), ("All files", "*.*")])).grid(row=8, column=2, padx=5)

        # 矿物列表
        ttk.Label(mineral_frame, text="已添加矿物：").pack(anchor="w", pady=(5, 0))
        list_frame = ttk.Frame(mineral_frame, style="Mineral.TFrame")
        list_frame.pack(fill="both", expand=True, pady=(0, 5))

        self.mineral_list = tk.Listbox(
            list_frame,
            height=10,
            bg="#151820",
            fg="#ffd666",
            selectbackground="#ffd666",
            selectforeground="#111318",
            relief="flat",
            highlightthickness=0,
        )
        self.mineral_list.pack(side="left", fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.mineral_list.yview)
        scrollbar.pack(side="right", fill="y")
        self.mineral_list.config(yscrollcommand=scrollbar.set)
        
        ttk.Button(mineral_frame, text="删除选中矿物", command=self.remove_mineral).pack(pady=5)
        
        # 生成按钮
        button_frame = ttk.Frame(root, style="Mineral.TFrame")
        button_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(button_frame, text="生成模组", command=self.generate_mod, 
                  style="Accent.TButton").pack(side="left", padx=5)
        ttk.Button(button_frame, text="保存配置", command=self.save_config).pack(side="left", padx=5)
        ttk.Button(button_frame, text="加载配置", command=self.load_config).pack(side="left", padx=5)
        ttk.Button(button_frame, text="关于作者", command=self.show_about).pack(side="right", padx=5)

        assets_frame = ttk.LabelFrame(root, text="资源导出/转换工具", padding=10, style="Mineral.TLabelframe")
        assets_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(assets_frame, text="inventoryimages导出目录(tex/xml):").grid(row=0, column=0, sticky="w", pady=2)
        inv_entry = tk.Entry(assets_frame, width=55, textvariable=self.inventory_export_dir_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        inv_entry.grid(row=0, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_frame, text="选择", command=self._choose_inventory_export_dir).grid(row=0, column=2, padx=5)

        ttk.Label(assets_frame, text="exported导出目录(scml):").grid(row=1, column=0, sticky="w", pady=2)
        scml_entry = tk.Entry(assets_frame, width=55, textvariable=self.scml_export_dir_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        scml_entry.grid(row=1, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_frame, text="选择", command=self._choose_scml_export_dir).grid(row=1, column=2, padx=5)

        ttk.Label(assets_frame, text="anim导出目录(zip):").grid(row=2, column=0, sticky="w", pady=2)
        anim_entry = tk.Entry(assets_frame, width=55, textvariable=self.anim_export_dir_var, bg="#151820", fg="#ffd666", insertbackground="#ffd666", relief="flat")
        anim_entry.grid(row=2, column=1, sticky="w", pady=2, padx=5)
        ttk.Button(assets_frame, text="选择", command=self._choose_anim_export_dir).grid(row=2, column=2, padx=5)

        tool_frame = ttk.Frame(assets_frame, style="Mineral.TFrame")
        tool_frame.grid(row=3, column=0, columnspan=3, sticky="w", pady=(8, 0))
        ttk.Button(tool_frame, text="启动PNG->TEX工具", command=self._open_png_to_tex_tool).pack(side="left", padx=(0, 8))
        ttk.Button(tool_frame, text="启动PNG->SCML工具", command=self._open_png_to_scml_tool).pack(side="left", padx=(0, 8))
        ttk.Button(tool_frame, text="启动SCML->ZIP工具", command=self._open_scml_to_zip_tool).pack(side="left")

    def _validate_lua_id(self, value: str) -> Tuple[bool, str]:
        """检查ID是否适合作为DST prefab/资源文件名。

        约束：只允许 a-zA-Z0-9_，且不能以数字开头。
        """
        if not value:
            return False, "ID不能为空"
        if value[0].isdigit():
            return False, "ID 不能以数字开头"
        for ch in value:
            if not (ch.isalnum() or ch == "_"):
                return False, "ID 只能包含字母/数字/下划线（不要有空格或中文）"
        return True, ""

    def _validate_new_mineral(self, mineral_id: str, rock_id: str) -> Tuple[bool, str]:
        ok, err = self._validate_lua_id(mineral_id)
        if not ok:
            return False, f"矿物ID不合法：{err}"
        ok, err = self._validate_lua_id(rock_id)
        if not ok:
            return False, f"矿石ID不合法：{err}"

        for m in self.minerals:
            if m.get("mineral_id") == mineral_id:
                return False, f"矿物ID重复：{mineral_id}"
            if m.get("rock_id") == rock_id:
                return False, f"矿石ID重复：{rock_id}"
        return True, ""
    def add_mineral(self):
        """添加矿物到列表"""
        mineral_id = self.mineral_id.get().strip()
        mineral_name = self.mineral_name.get().strip()
        rock_id = self.rock_id.get().strip()
        rock_name = self.rock_name.get().strip()

        hunger = self.hunger_value.get().strip()
        health = self.health_value.get().strip()
        sanity = self.sanity_value.get().strip()
        stack_label = self.stack_size_combo.get()
        fuel_label = self.fuel_level_combo.get()
        
        if not all([mineral_id, mineral_name, rock_id, rock_name]):
            messagebox.showwarning("警告", "请填写所有矿物信息")
            return

        ok, err = self._validate_new_mineral(mineral_id=mineral_id, rock_id=rock_id)
        if not ok:
            messagebox.showwarning("警告", err)
            return

        def _to_float(value: str, default: float = 0.0) -> float:
            try:
                return float(value)
            except (TypeError, ValueError):
                return default
        
        mineral_data = {
            "mineral_id": mineral_id,
            "mineral_name": mineral_name,
            "rock_id": rock_id,
            "rock_name": rock_name,
            "hunger": _to_float(hunger, 1.0),
            "health": _to_float(health, 0.0),
            "sanity": _to_float(sanity, 0.0),
            "is_fuel": self.is_fuel_var.get(),
            "spawn_in_world": self.spawn_in_world_var.get(),
            "use_coal_template": self.use_coal_template_var.get(),
            "glow": self.glow_var.get(),
            "stack_size_const": self.stack_label_to_key.get(stack_label, "STACK_SIZE_MEDITEM"),
            "fuel_value_const": self.fuel_label_to_key.get(fuel_label, "MED_FUEL"),
            "assets": {
                "mineral_inv_tex": self.mineral_inv_tex_var.get().strip(),
                "mineral_inv_xml": self.mineral_inv_xml_var.get().strip(),
                "rock_inv_tex": self.rock_inv_tex_var.get().strip(),
                "rock_inv_xml": self.rock_inv_xml_var.get().strip(),

                "mineral_inv_png": self.mineral_inv_png_var.get().strip(),
                "rock_inv_png": self.rock_inv_png_var.get().strip(),
                "mineral_anim_png_dir": self.mineral_anim_png_dir_var.get().strip(),
                "rock_anim_png_dir": self.rock_anim_png_dir_var.get().strip(),

                "mineral_anim_zip": self.mineral_anim_zip_var.get().strip(),
                "mineral_anim_zip1": self.mineral_anim_zip1_var.get().strip(),
                "mineral_anim_zip2": self.mineral_anim_zip2_var.get().strip(),
                "mineral_anim_zip3": self.mineral_anim_zip3_var.get().strip(),
                "rock_anim_zip": self.rock_anim_zip_var.get().strip(),
            },
        }
        
        self.minerals.append(mineral_data)
        world_flag = "世界生成" if mineral_data["spawn_in_world"] else "仅掉落物"
        self.mineral_list.insert(
            tk.END,
            f"{mineral_name} ({mineral_id}) - {rock_name} ({rock_id}) [{world_flag}]",
        )
        
        # 清空输入框
        self.mineral_id.delete(0, tk.END)
        self.mineral_name.delete(0, tk.END)
        self.rock_id.delete(0, tk.END)
        self.rock_name.delete(0, tk.END)
        self.hunger_value.delete(0, tk.END)
        self.hunger_value.insert(0, "1")
        self.health_value.delete(0, tk.END)
        self.health_value.insert(0, "0")
        self.sanity_value.delete(0, tk.END)
        self.sanity_value.insert(0, "0")
        self.is_fuel_var.set(True)
        self.spawn_in_world_var.set(True)
        self.glow_var.set(False)
        self.stack_size_combo.current(1)
        self.fuel_level_combo.current(2)

        self.mineral_inv_tex_var.set("")
        self.mineral_inv_xml_var.set("")
        self.rock_inv_tex_var.set("")
        self.rock_inv_xml_var.set("")
        self.mineral_inv_png_var.set("")
        self.rock_inv_png_var.set("")
        self.mineral_anim_png_dir_var.set("")
        self.rock_anim_png_dir_var.set("")
        self.mineral_anim_zip_var.set("")
        self.mineral_anim_zip1_var.set("")
        self.mineral_anim_zip2_var.set("")
        self.mineral_anim_zip3_var.set("")
        self.rock_anim_zip_var.set("")
        
    def remove_mineral(self):
        """删除选中的矿物"""
        selection = self.mineral_list.curselection()
        if selection:
            index = selection[0]
            self.mineral_list.delete(index)
            self.minerals.pop(index)

    def _choose_file_to_var(self, var: tk.StringVar, filetypes):
        f = filedialog.askopenfilename(filetypes=filetypes)
        if f:
            var.set(f)

    def _choose_dir_to_var(self, var: tk.StringVar):
        d = filedialog.askdirectory(title="选择文件夹")
        if d:
            var.set(d)
            
    def save_config(self):
        """保存配置到JSON文件"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            config = {
                "mod_name": self.mod_name.get(),
                "author": self.author.get(),
                "version": self.version.get(),
                "description": self.description.get("1.0", tk.END).strip(),
                "minerals": self.minerals
            }
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("成功", "配置已保存")
            
    def load_config(self):
        """从JSON文件加载配置"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            with open(filename, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            self.mod_name.delete(0, tk.END)
            self.mod_name.insert(0, config.get("mod_name", ""))
            
            self.author.delete(0, tk.END)
            self.author.insert(0, config.get("author", ""))
            
            self.version.delete(0, tk.END)
            self.version.insert(0, config.get("version", "1.0"))
            
            self.description.delete("1.0", tk.END)
            self.description.insert("1.0", config.get("description", ""))
            
            self.minerals = config.get("minerals", [])
            self.mineral_list.delete(0, tk.END)
            for m in self.minerals:
                world_flag = "世界生成" if m.get("spawn_in_world", True) else "仅掉落物"
                self.mineral_list.insert(
                    tk.END,
                    f"{m['mineral_name']} ({m['mineral_id']}) - {m['rock_name']} ({m['rock_id']}) [{world_flag}]",
                )
            
            messagebox.showinfo("成功", "配置已加载")
    
    def generate_mod(self):
        """生成模组文件"""
        if not self.minerals:
            self._apply_default_coal_preset()

        mod_name = self.mod_name.get().strip()
        if not mod_name:
            mod_name = "默认煤矿模组"
            self.mod_name.delete(0, tk.END)
            self.mod_name.insert(0, mod_name)
        
        output_dir = filedialog.askdirectory(title="选择输出目录")
        if not output_dir:
            return
        
        try:
            mod_dir = self._create_mod_structure(output_dir, mod_name)

            self._copy_exported_assets_into_mod(mod_dir)

            missing = self._collect_missing_assets(mod_dir)
            if missing:
                messagebox.showwarning(
                    "提示",
                    "模组已生成，但检测到缺少资源文件（进游戏可能会报错/显示粉方块）。\n\n"
                    + "\n".join(missing),
                )
            else:
                messagebox.showinfo("成功", f"模组已生成到: {output_dir}")
        except Exception as e:
            messagebox.showerror("错误", f"生成模组时出错: {str(e)}")

    def _apply_default_coal_preset(self):
        """当用户没有填写任何矿物时，自动注入一个可运行的煤矿预设。"""
        # 避免重复注入
        for m in self.minerals:
            if m.get("mineral_id") == "coals" or m.get("rock_id") == "rock_coal":
                return

        inv_dir = os.path.join(self.template_dir, "images", "inventoryimages")
        anim_dir = os.path.join(self.template_dir, "anim")

        mineral_data = {
            "mineral_id": "coals",
            "mineral_name": "煤矿石",
            "rock_id": "rock_coal",
            "rock_name": "自然生成的煤矿石",
            "hunger": 1.0,
            "health": 0.0,
            "sanity": 0.0,
            "is_fuel": True,
            "spawn_in_world": True,
            "use_coal_template": False,
            "glow": False,
            "stack_size_const": "STACK_SIZE_MEDITEM",
            "fuel_value_const": "MED_FUEL",
            "assets": {
                "mineral_inv_tex": os.path.join(inv_dir, "coals.tex"),
                "mineral_inv_xml": os.path.join(inv_dir, "coals.xml"),
                "rock_inv_tex": os.path.join(inv_dir, "rock_coal.tex"),
                "rock_inv_xml": os.path.join(inv_dir, "rock_coal.xml"),
                "mineral_anim_zip": os.path.join(anim_dir, "coals.zip"),
                "rock_anim_zip": os.path.join(anim_dir, "rock_coal.zip"),
            },
        }

        self.minerals.append(mineral_data)
        self.mineral_list.insert(tk.END, "煤矿石 (coals) - 自然生成的煤矿石 (rock_coal) [世界生成]")
    
    def _create_mod_structure(self, output_dir: str, mod_name: str) -> str:
        """创建模组文件结构"""
        mod_dir = os.path.join(output_dir, mod_name)
        os.makedirs(mod_dir, exist_ok=True)
        
        # 创建目录结构
        os.makedirs(os.path.join(mod_dir, "scripts", "prefabs"), exist_ok=True)
        os.makedirs(os.path.join(mod_dir, "images", "inventoryimages"), exist_ok=True)
        os.makedirs(os.path.join(mod_dir, "anim"), exist_ok=True)
        os.makedirs(os.path.join(mod_dir, "exported"), exist_ok=True)

        # 复制模板基础文件（可选，但能显著减少“缺文件”导致的加载失败）
        self._copy_template_basics(mod_dir)
        
        # 生成modinfo.lua
        self._generate_modinfo(mod_dir)
        
        # 生成modmain.lua
        self._generate_modmain(mod_dir)
        
        # 生成modworldgenmain.lua
        self._generate_modworldgenmain(mod_dir)
        
        # 生成prefab文件
        for mineral in self.minerals:
            self._generate_mineral_prefab(mod_dir, mineral)
            self._generate_rock_prefab(mod_dir, mineral)

        return mod_dir

    def _copy_template_basics(self, mod_dir: str):
        """从模板复制一些基础文件/目录。

        说明：不会覆盖你刚生成的 lua（只复制 icon/manifest/shaders）。
        """
        if not os.path.isdir(self.template_dir):
            return

        for filename in ["mod.manifest", "modicon.tex", "modicon.xml"]:
            src = os.path.join(self.template_dir, filename)
            dst = os.path.join(mod_dir, filename)
            if os.path.isfile(src) and not os.path.exists(dst):
                shutil.copy2(src, dst)

        src_shaders = os.path.join(self.template_dir, "shaders")
        dst_shaders = os.path.join(mod_dir, "shaders")
        if os.path.isdir(src_shaders) and not os.path.exists(dst_shaders):
            shutil.copytree(src_shaders, dst_shaders)

    def _collect_missing_assets(self, mod_dir: str) -> List[str]:
        """扫描生成后的目录，列出缺失的关键资源文件。"""
        missing: List[str] = []

        check_scml = bool(self.scml_export_dir_var.get().strip())

        for mineral in self.minerals:
            mineral_id = mineral["mineral_id"]
            rock_id = mineral["rock_id"]

            # inventory images
            for item_id in [mineral_id, rock_id]:
                for ext in [".xml", ".tex"]:
                    p = os.path.join(mod_dir, "images", "inventoryimages", f"{item_id}{ext}")
                    if not os.path.isfile(p):
                        missing.append(os.path.relpath(p, mod_dir))

            # anim
            use_coal_template = bool(mineral.get("use_coal_template", False))
            if use_coal_template:
                for suffix in ["", "_1", "_2", "_3"]:
                    p = os.path.join(mod_dir, "anim", f"{mineral_id}{suffix}.zip")
                    if not os.path.isfile(p):
                        missing.append(os.path.relpath(p, mod_dir))
            else:
                p = os.path.join(mod_dir, "anim", f"{mineral_id}.zip")
                if not os.path.isfile(p):
                    missing.append(os.path.relpath(p, mod_dir))

            # rock anim
            rock_name_for_anim = self._rock_anim_name(rock_id)
            p = os.path.join(mod_dir, "anim", f"rock_{rock_name_for_anim}.zip")
            if not os.path.isfile(p):
                missing.append(os.path.relpath(p, mod_dir))

            if check_scml:
                scml_dir = os.path.join(mod_dir, "exported")
                if os.path.isdir(scml_dir):
                    scml_file = os.path.join(scml_dir, f"{mineral_id}.scml")
                    if not os.path.isfile(scml_file):
                        missing.append(os.path.relpath(scml_file, mod_dir))

        return sorted(set(missing))

    def _choose_inventory_export_dir(self):
        d = filedialog.askdirectory(title="选择inventoryimages导出目录(tex/xml所在目录)")
        if d:
            self.inventory_export_dir_var.set(d)

    def _choose_scml_export_dir(self):
        d = filedialog.askdirectory(title="选择exported导出目录(scml所在目录)")
        if d:
            self.scml_export_dir_var.set(d)

    def _choose_anim_export_dir(self):
        d = filedialog.askdirectory(title="选择anim导出目录(zip所在目录)")
        if d:
            self.anim_export_dir_var.set(d)

    def _tool_path(self, filename: str) -> str:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_dir, filename)

    def _open_tool(self, exe_filename: str):
        exe_path = self._tool_path(exe_filename)
        if not os.path.isfile(exe_path):
            messagebox.showwarning("提示", f"未找到工具：{exe_filename}")
            return
        try:
            subprocess.Popen([exe_path], cwd=os.path.dirname(exe_path))
        except Exception as e:
            messagebox.showerror("错误", f"启动工具失败：{str(e)}")

    def _open_png_to_tex_tool(self):
        self._open_tool("tex.exe")

    def _open_png_to_scml_tool(self):
        self._open_tool("scml.exe")

    def _open_scml_to_zip_tool(self):
        self._open_tool("zip.exe")

    def _copy_exported_assets_into_mod(self, mod_dir: str):
        inv_src = self.inventory_export_dir_var.get().strip()
        scml_src = self.scml_export_dir_var.get().strip()
        anim_src = self.anim_export_dir_var.get().strip()

        inv_dst = os.path.join(mod_dir, "images", "inventoryimages")
        scml_dst = os.path.join(mod_dir, "exported")
        anim_dst = os.path.join(mod_dir, "anim")

        def _copy_if_exists(src: str, dst: str):
            if os.path.isfile(src):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)

        for mineral in self.minerals:
            mineral_id = mineral["mineral_id"]
            rock_id = mineral["rock_id"]
            rock_anim_name = self._rock_anim_name(rock_id)

            assets = mineral.get("assets") or {}

            mineral_inv_tex = (assets.get("mineral_inv_tex") or "").strip()
            mineral_inv_xml = (assets.get("mineral_inv_xml") or "").strip()
            rock_inv_tex = (assets.get("rock_inv_tex") or "").strip()
            rock_inv_xml = (assets.get("rock_inv_xml") or "").strip()

            mineral_anim_zip = (assets.get("mineral_anim_zip") or "").strip()
            mineral_anim_zip1 = (assets.get("mineral_anim_zip1") or "").strip()
            mineral_anim_zip2 = (assets.get("mineral_anim_zip2") or "").strip()
            mineral_anim_zip3 = (assets.get("mineral_anim_zip3") or "").strip()
            rock_anim_zip = (assets.get("rock_anim_zip") or "").strip()

            if mineral_inv_tex:
                _copy_if_exists(mineral_inv_tex, os.path.join(inv_dst, f"{mineral_id}.tex"))
            if mineral_inv_xml:
                _copy_if_exists(mineral_inv_xml, os.path.join(inv_dst, f"{mineral_id}.xml"))
            if rock_inv_tex:
                _copy_if_exists(rock_inv_tex, os.path.join(inv_dst, f"{rock_id}.tex"))
            if rock_inv_xml:
                _copy_if_exists(rock_inv_xml, os.path.join(inv_dst, f"{rock_id}.xml"))

            use_coal_template = bool(mineral.get("use_coal_template", False))
            if mineral_anim_zip:
                _copy_if_exists(mineral_anim_zip, os.path.join(anim_dst, f"{mineral_id}.zip"))
            if use_coal_template:
                if mineral_anim_zip1:
                    _copy_if_exists(mineral_anim_zip1, os.path.join(anim_dst, f"{mineral_id}_1.zip"))
                if mineral_anim_zip2:
                    _copy_if_exists(mineral_anim_zip2, os.path.join(anim_dst, f"{mineral_id}_2.zip"))
                if mineral_anim_zip3:
                    _copy_if_exists(mineral_anim_zip3, os.path.join(anim_dst, f"{mineral_id}_3.zip"))
            if rock_anim_zip:
                _copy_if_exists(rock_anim_zip, os.path.join(anim_dst, f"rock_{rock_anim_name}.zip"))

            if inv_src and os.path.isdir(inv_src):
                for item_id in [mineral_id, rock_id]:
                    for ext in [".tex", ".xml"]:
                        _copy_if_exists(
                            os.path.join(inv_src, f"{item_id}{ext}"),
                            os.path.join(inv_dst, f"{item_id}{ext}"),
                        )

            if scml_src and os.path.isdir(scml_src):
                _copy_if_exists(
                    os.path.join(scml_src, f"{mineral_id}.scml"),
                    os.path.join(scml_dst, f"{mineral_id}.scml"),
                )
                _copy_if_exists(
                    os.path.join(scml_src, f"rock_{rock_anim_name}.scml"),
                    os.path.join(scml_dst, f"rock_{rock_anim_name}.scml"),
                )

            if anim_src and os.path.isdir(anim_src):
                use_coal_template = bool(mineral.get("use_coal_template", False))
                if use_coal_template:
                    for suffix in ["", "_1", "_2", "_3"]:
                        _copy_if_exists(
                            os.path.join(anim_src, f"{mineral_id}{suffix}.zip"),
                            os.path.join(anim_dst, f"{mineral_id}{suffix}.zip"),
                        )
                else:
                    _copy_if_exists(
                        os.path.join(anim_src, f"{mineral_id}.zip"),
                        os.path.join(anim_dst, f"{mineral_id}.zip"),
                    )

                _copy_if_exists(
                    os.path.join(anim_src, f"rock_{rock_anim_name}.zip"),
                    os.path.join(anim_dst, f"rock_{rock_anim_name}.zip"),
                )

    def _rock_anim_name(self, rock_id: str) -> str:
        # 与模板一致：rock_XXX.zip 的 XXX 是 MakeRock(name) 传入的 name。
        # 如果用户填了 rock_coal，则 name 取 coal；否则直接取 rock_id。
        return rock_id[len("rock_") :] if rock_id.startswith("rock_") else rock_id
    
    def _generate_modinfo(self, mod_dir: str):
        """生成modinfo.lua文件"""
        content = f'''-- 版权归橙小幸所有
-- B站: https://space.bilibili.com/389114232
-- GitHub: https://github.com/Orangeluck888
-- 禁止盗用

name = "{self.mod_name.get()}"
author = "{self.author.get()}"
description = [[
{self.description.get("1.0", tk.END).strip()}
]]

version = "{self.version.get()}"
forumthread = ""
api_version = 10

dst_compatible = true
all_clients_require_mod = true

icon_atlas = "modicon.xml"
icon = "modicon.tex"

server_filter_tags = {{}}

configuration_options = {{
'''
        
        for mineral in self.minerals:
            if not mineral.get("spawn_in_world", True):
                continue
            content += f'''
    {{
        name = "{mineral['rock_id']}_regions",
        label = "{mineral['rock_name']}刷新地区",
        hover = "选择矿石的刷新地点",
        options = {{
            {{description = "石头地区(默认)", data = 1}},
            {{description = "石头地区+沼泽地区", data = 2}},
            {{description = "石头+沼泽+森林", data = 3}},
            {{description = "几乎任何地方", data = 4}},
        }},
        default = 1,
    }},
    {{
        name = "{mineral['rock_id']}_rate",
        label = "{mineral['rock_name']}刷新速率",
        hover = "选择矿石的刷新数量",
        options = {{
            {{description = "超级稀有", data = 0.3}},
            {{description = "稀有", data = 0.6}},
            {{description = "默认", data = 1.5}},
            {{description = "比默认多一点", data = 1.8}},
            {{description = "很多", data = 2.0}},
            {{description = "超级多", data = 3.0}},
        }},
        default = 1.5,
    }},
'''
        
        content += "}\n"
        
        with open(os.path.join(mod_dir, "modinfo.lua"), 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _generate_modmain(self, mod_dir: str):
        """生成modmain.lua文件"""
        content = '''-- 版权归橙小幸所有
-- B站: https://space.bilibili.com/389114232
-- GitHub: https://github.com/Orangeluck888
-- 禁止盗用

GLOBAL.setmetatable(env,{__index=function(t,k) return GLOBAL.rawget(GLOBAL,k) end})

PrefabFiles = {
'''
        
        for mineral in self.minerals:
            content += f'    "{mineral["mineral_id"]}",\n'
            content += f'    "{mineral["rock_id"]}",\n'
        
        content += "}\n\nAssets = {\n"
        
        for mineral in self.minerals:
            for item_id in [mineral["mineral_id"], mineral["rock_id"]]:
                content += f'''    Asset("ATLAS", "images/inventoryimages/{item_id}.xml"),
    Asset("IMAGE", "images/inventoryimages/{item_id}.tex"),
'''
        
        content += "}\n\n"
        
        for mineral in self.minerals:
            for item_id in [mineral["mineral_id"], mineral["rock_id"]]:
                content += f'AddMinimapAtlas("images/inventoryimages/{item_id}.xml")\n'
        
        content += "\nlocal STRINGS = GLOBAL.STRINGS\n\n"
        
        for mineral in self.minerals:
            content += f'''STRINGS.NAMES.{mineral["rock_id"].upper()} = "{mineral["rock_name"]}"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.{mineral["rock_id"].upper()} = "一个{mineral["rock_name"]}。"

STRINGS.NAMES.{mineral["mineral_id"].upper()} = "{mineral["mineral_name"]}"
STRINGS.CHARACTERS.GENERIC.DESCRIBE.{mineral["mineral_id"].upper()} = "{mineral["rock_name"]}的产物。"

'''
        
        with open(os.path.join(mod_dir, "modmain.lua"), 'w', encoding='utf-8') as f:
            f.write(content)

    def _generate_modworldgenmain(self, mod_dir: str):
        """生成modworldgenmain.lua文件"""
        content = '''-- 版权归橙小幸所有
-- B站: https://space.bilibili.com/389114232
-- GitHub: https://github.com/Orangeluck888
-- 禁止盗用

'''
        
        for mineral in self.minerals:
            if not mineral.get("spawn_in_world", True):
                continue
            rock_id = mineral["rock_id"]
            content += f'''local {rock_id}_rate = (GetModConfigData("{rock_id}_rate")/4)
local {rock_id}_regions = (GetModConfigData("{rock_id}_regions"))

'''
        
        for mineral in self.minerals:
            if not mineral.get("spawn_in_world", True):
                continue
            rock_id = mineral["rock_id"]
            content += f'''
-- {mineral["rock_name"]}生成配置
AddRoomPreInit("BGDirt", function(room)
    room.contents.distributeprefabs.{rock_id} = {rock_id}_rate/3
end)

AddRoomPreInit("BGBadlands", function(room)
    room.contents.distributeprefabs.{rock_id} = {rock_id}_rate/3
end)

AddRoomPreInit("BGChessRocky", function(room)
    room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/2)
end)

AddRoomPreInit("BGRocky", function(room)
    room.contents.distributeprefabs.{rock_id} = {rock_id}_rate
end)

AddRoomPreInit("Rocky", function(room)
    room.contents.distributeprefabs.{rock_id} = {rock_id}_rate
end)

print("Spawned {mineral['rock_name']} in Rocky Biomes")

if {rock_id}_regions~=nil then
    if {rock_id}_regions>1 then
        AddRoomPreInit("Marsh", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/16)
        end)
        AddRoomPreInit("BGMarsh", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/16)
        end)
        AddRoomPreInit("SlightlyMermySwamp", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/16)
        end)
        print("Spawned {mineral['rock_name']} in Marsh Biomes")
    end
    
    if {rock_id}_regions>2 then
        AddRoomPreInit("CrappyForest", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/20)
        end)
        AddRoomPreInit("Forest", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/20)
        end)
        AddRoomPreInit("DeepForest", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/20)
        end)
        AddRoomPreInit("CrappyDeepForest", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/20)
        end)
        AddRoomPreInit("BGForest", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/20)
        end)
        print("Spawned {mineral['rock_name']} in Forest Biomes")
    end
    
    if {rock_id}_regions>3 then
        AddRoomPreInit("BGNoise", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/60)
        end)
        AddRoomPreInit("Plain", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/80)
        end)
        AddRoomPreInit("BarePlain", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/50)
        end)
        AddRoomPreInit("BGSavanna", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/70)
        end)
        AddRoomPreInit("BGGrass", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/50)
        end)
        AddRoomPreInit("EvilFlowerPatch", function(room)
            room.contents.distributeprefabs.{rock_id} = ({rock_id}_rate/50)
        end)
        print("Spawned {mineral['rock_name']} everywhere")
    end
else
    print("{rock_id}_regions is nil")
end

'''
        
        with open(os.path.join(mod_dir, "modworldgenmain.lua"), 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _generate_mineral_prefab(self, mod_dir: str, mineral: Dict):
        """生成矿物掉落物prefab文件"""
        mineral_id = mineral["mineral_id"]
        mineral_name = mineral["mineral_name"]
        hunger = mineral.get("hunger", 1.0)
        health = mineral.get("health", 0.0)
        sanity = mineral.get("sanity", 0.0)
        is_fuel = mineral.get("is_fuel", True)
        # 是否按煤矿模板运行的标记，后续如果需要可在此基础上细化行为
        use_coal_template = mineral.get("use_coal_template", False)
        glow = mineral.get("glow", False)
        stack_size_const = mineral.get("stack_size_const", "STACK_SIZE_MEDITEM")
        fuel_value_const = mineral.get("fuel_value_const", "MED_FUEL")

        # 动画资源：
        # - 普通模式：仅需要 anim/<mineral_id>.zip（和你模板里的 coals.zip/redheart.zip 一致）
        # - 煤矿动画模板模式：需要 anim/<mineral_id>.zip + _1/_2/_3（用于多套动作/形态）
        if use_coal_template:
            anim_assets = f'''    Asset("ANIM", "anim/{mineral_id}.zip"),
    Asset("ANIM", "anim/{mineral_id}_1.zip"),
    Asset("ANIM", "anim/{mineral_id}_2.zip"),
    Asset("ANIM", "anim/{mineral_id}_3.zip"),'''
        else:
            anim_assets = f'''    Asset("ANIM", "anim/{mineral_id}.zip"),'''

        fuel_block = ""
        if is_fuel:
            fuel_block = f'''
    inst:AddComponent("fuel")
    inst.components.fuel.fuelvalue = TUNING.{fuel_value_const}
'''

        glow_block = ""
        if glow:
            glow_block = '''
    inst.entity:AddLight()
    inst.Light:SetRadius(1.5)
    inst.Light:SetFalloff(0.7)
    inst.Light:SetIntensity(0.8)
    inst.Light:SetColour(255/255, 215/255, 0/255)
    inst.Light:Enable(true)
'''
        
        content = f'''-- 版权归橙小幸所有
-- B站: https://space.bilibili.com/389114232
-- GitHub: https://github.com/Orangeluck888
-- 禁止盗用

local Assets = {{
{anim_assets}
    Asset("ATLAS", "images/inventoryimages/{mineral_id}.xml"),
    Asset("IMAGE", "images/inventoryimages/{mineral_id}.tex"),
}}

local names = {{ "f1", "f2", "f3" }}

local function onsave(inst, data)
    data.anim = inst.animname
end

local function onload(inst, data)
    if data and data.anim then
        inst.animname = data.anim
        inst.AnimState:PlayAnimation(inst.animname)
    end
end

local function MainFunction()
    local inst = CreateEntity()

    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddNetwork()

    MakeInventoryPhysics(inst)

    local minimap = inst.entity:AddMiniMapEntity()
    minimap:SetIcon("{mineral_id}.tex")
    
    inst.AnimState:SetBank("{mineral_id}")
    inst.AnimState:SetBuild("{mineral_id}")

{glow_block}

    inst:AddTag("molebait")
    inst:AddTag("quakedebris")
    
    MakeInventoryFloatable(inst, "small", 0.05, {{1.2, 0.75, 1.2}})

    inst.entity:SetPristine()

    if not TheWorld.ismastersim then
        return inst
    end

    inst.animname = names[math.random(#names)]
    inst.AnimState:PlayAnimation(inst.animname)

    inst:AddComponent("edible")
    inst.components.edible.foodtype = FOODTYPE.ELEMENTAL
    inst.components.edible.hungervalue = {hunger}
    inst.components.edible.healthvalue = {health}
    inst.components.edible.sanityvalue = {sanity}

    inst:AddComponent("tradable")
    inst.components.tradable.rocktribute = 1

    inst:AddComponent("stackable")
    inst.components.stackable.maxsize = TUNING.{stack_size_const}
    
    inst:AddComponent("inspectable")

    inst:AddComponent("inventoryitem")
    inst.components.inventoryitem:SetSinks(true)
    inst.components.inventoryitem.imagename = "{mineral_id}"
    inst.components.inventoryitem.atlasname = "images/inventoryimages/{mineral_id}.xml"

{fuel_block}

    inst:AddComponent("bait")

    MakeSmallBurnable(inst, TUNING.LARGE_BURNTIME)
    MakeHauntableLaunchAndSmash(inst)

    inst.OnSave = onsave
    inst.OnLoad = onload

    return inst
end

return Prefab("common/inventory/{mineral_id}", MainFunction, Assets)
'''
        
        prefab_path = os.path.join(mod_dir, "scripts", "prefabs", f"{mineral_id}.lua")
        with open(prefab_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def _generate_rock_prefab(self, mod_dir: str, mineral: Dict):
        """生成矿石prefab文件"""
        rock_id = mineral["rock_id"]
        mineral_id = mineral["mineral_id"]
        rock_name = mineral["rock_name"]

        rock_anim_name = self._rock_anim_name(rock_id)
        
        content = f'''-- 版权归橙小幸所有
-- B站: https://space.bilibili.com/389114232
-- GitHub: https://github.com/Orangeluck888
-- 禁止盗用

require "prefabutil"

function MakeRock(name)
    local fname = "rock_"..name
    local fn = nil

    local assets = {{
        Asset("ANIM", "anim/"..fname..".zip"),
    }}
    local prefabs = {{"rocks", "flint", "goldnugget", "{mineral_id}"}}

    SetSharedLootTable('{rock_id}', {{
        {{'rocks', 0.60}},
        {{'rocks', 0.30}},
        {{'rocks', 0.15}},
        {{'{mineral_id}', 0.7}},
        {{'{mineral_id}', 0.4}},
        {{'{mineral_id}', 0.2}},
        {{'flint', 0.40}},
        {{'goldnugget', 0.02}},
    }})

    local MAXWORK = 10
    local MEDIUM = 6
    local LOW = 3

    local function OnWork(inst, worker, workleft)
        local pt = Point(inst.Transform:GetWorldPosition())
        if workleft <= 0 then
            inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
            inst.components.lootdropper:DropLoot(pt)
            inst:Remove()
        elseif workleft < TUNING.ROCKS_MINE / 3 then
            inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
            inst.components.lootdropper:DropLoot(pt)
            inst.AnimState:PlayAnimation("low")
        elseif workleft < TUNING.ROCKS_MINE * 2 / 3 then
            inst.SoundEmitter:PlaySound("dontstarve/wilson/rock_break")
            inst.components.lootdropper:DropLoot(pt)
            inst.AnimState:PlayAnimation("med")
        else
            inst.AnimState:PlayAnimation("full")
        end
    end

    local function rock_fn(table)
        local inst = CreateEntity()

        inst.entity:AddTransform()
        inst.entity:AddAnimState()
        inst.entity:AddSoundEmitter()
        inst.entity:AddMiniMapEntity()
        inst.entity:AddNetwork()
    
        MakeObstaclePhysics(inst, 1)

        local minimap = inst.entity:AddMiniMapEntity()
        minimap:SetIcon("{rock_id}.png")

        inst.AnimState:SetBank(fname)
        inst.AnimState:SetBuild(fname)
        inst.AnimState:PlayAnimation("full")

        inst:AddTag("boulder")

        MakeSnowCoveredPristine(inst)

        inst.entity:SetPristine()

        if not TheWorld.ismastersim then
            return inst
        end

        inst:AddComponent("lootdropper")
        inst.components.lootdropper:SetChanceLootTable(table)

        inst:AddComponent("workable")
        inst.components.workable:SetWorkAction(ACTIONS.MINE)
        inst.components.workable:SetWorkLeft(TUNING.ROCKS_MINE)
        inst.components.workable:SetOnWorkCallback(OnWork)

        local color = 0.5 + math.random() * 0.5
        inst.AnimState:SetMultColour(color, color, color, 1)

        inst:AddComponent("inspectable")

        MakeSnowCovered(inst)
        MakeHauntableWork(inst)

        return inst
    end

    local function {rock_anim_name}_rock()
        local inst = rock_fn('{rock_id}')
        if not TheWorld.ismastersim then
            return inst
        end
        inst.components.inspectable.nameoverride = "{rock_id.upper()}"
        return inst
    end

    if name == "{rock_anim_name}" then
        fn = {rock_anim_name}_rock
    end
    return Prefab(fname, fn, assets, prefabs)
end

return MakeRock("{rock_anim_name}")
'''
        
        prefab_path = os.path.join(mod_dir, "scripts", "prefabs", f"{rock_id}.lua")
        with open(prefab_path, 'w', encoding='utf-8') as f:
            f.write(content)

    def show_about(self):
        """显示作者与版权信息"""
        info = (
            "饥荒联机版矿物模组制作工具\n"
            "Don't Starve Together Mineral Mod Generator\n\n"
            "作者: 橙小幸\n"
            "版权归橙小幸所有  禁止盗用\n\n"
            "B站: https://space.bilibili.com/389114232\n"
            "GitHub: https://github.com/Orangeluck888\n"
            "QQ群: 1042944194 欢迎加入"
        )
        messagebox.showinfo("关于作者", info)

    def run(self):
        """运行应用"""
        self.window.mainloop()


if __name__ == "__main__":
    app = MineralModGenerator()
    app.run()
