import re
import base64
from typing import List, Optional, Tuple
import pandas as pd
from io import BytesIO

BOOKTABS_CMDS = [r"\toprule", r"\midrule", r"\bottomrule"]
LINE_CMDS = [r"\hline"]

# -------- 基础清洗 --------
def _strip_comments(s: str) -> str:
    """去掉 LaTeX 注释"""
    return re.sub(r"(?<!\\)%.*", "", s)

def _unescape_latex_text(s: str) -> str:
    """更强大的 LaTeX 文本清理"""
    if not s:
        return ""
    
    # 先去掉字体大小命令（无参数的）
    s = re.sub(r"\\(?:footnotesize|small|scriptsize|tiny|large|Large|LARGE|huge|Huge)\s*", "", s)
    
    # 递归处理嵌套的文本样式命令（支持嵌套）
    max_iterations = 10  # 防止无限循环
    for _ in range(max_iterations):
        old_s = s
        # 处理 \textbf, \textit, \emph, \underline 等
        s = re.sub(r"\\(?:textbf|textit|emph|underline|textrm|textsf|texttt)\s*\{([^{}]*)\}", r"\1", s)
        if s == old_s:
            break
    
    # 常见转义还原
    replacements = {
        r"\%": "%",
        r"\_": "_",
        r"\&": "&",
        r"\#": "#",
        r"\$": "$",
        r"\{": "{",
        r"\}": "}",
        r"``": """,
        r"''": """,
        r"---": "—",
        r"--": "–",
        r"~": " ",  # 不换行空格
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    
    # 去掉多余空白
    s = re.sub(r"\s+", " ", s).strip()
    return s

def _remove_booktabs_and_rules(line: str) -> str:
    """移除表格线命令"""
    for cmd in BOOKTABS_CMDS + LINE_CMDS:
        line = line.replace(cmd, "")
    line = re.sub(r"\\cline\{[0-9\-,]+\}", "", line)
    return line

# -------- 解析 \multicolumn / \multirow --------
_multicolumn_re = re.compile(r"\\multicolumn\{(\d+)\}\{[^}]*\}\{([^{}]*)\}")
_multirow_re = re.compile(r"\\multirow\{(\d+)\}\{[^}]*\}\{([^{}]*)\}")

def _expand_multicolumn(cell: str) -> Tuple[int, str, str]:
    """展开 multicolumn，返回 (colspan, text, alignment)"""
    m = _multicolumn_re.search(cell)
    if not m:
        return 1, cell, ""
    span = int(m.group(1))
    txt = m.group(2)
    # 提取对齐方式（如果需要的话）
    align_match = re.search(r"\\multicolumn\{\d+\}\{([^}]*)\}", cell)
    alignment = align_match.group(1) if align_match else ""
    return span, txt, alignment

def _is_metadata_row(cells: List[str], expected_cols: int) -> bool:
    """
    判断是否为元数据行（标题、说明等）
    特征：
    1. 整行只有一个 multicolumn 跨越所有列
    2. 内容包含 \textbf, \emph 等格式化命令（标题特征）
    3. 或者整行为空
    """
    if len(cells) != 1:
        return False
    
    cell = cells[0].strip()
    
    # 检查是否为空行
    if not cell or cell == r"\emph{None}":
        return True
    
    # 检查是否有跨越所有列的 multicolumn
    m = re.search(r"\\multicolumn\{(\d+)\}", cell)
    if m:
        colspan = int(m.group(1))
        # 如果跨越的列数等于或接近总列数，认为是元数据行
        if expected_cols > 0 and colspan >= expected_cols - 1:
            return True
    
    return False

def _row_is_mostly_empty(cells: List[str]) -> bool:
    """
    判断一行是否大部分为空（可能是占位行）
    """
    if not cells:
        return True
    
    non_empty = 0
    for c in cells:
        # 检查是否为空的 multicolumn
        if r"\multicolumn" in c:
            m = re.search(r"\\multicolumn\{\d+\}\{[^}]*\}\{([^}]*)\}", c)
            if m and not m.group(1).strip():
                continue
        elif c.strip():
            non_empty += 1
    
    # 如果非空单元格少于30%，认为是占位行
    return non_empty < len(cells) * 0.3

# -------- 拆分行和列 --------
def _split_rows(tbody: str) -> List[str]:
    """按 \\ 拆分行"""
    # 标准化行结束符
    tbody = re.sub(r"\\\\\s*(\[[^\]]*\])?", "ROWEND", tbody)
    parts = [p.strip() for p in tbody.split("ROWEND")]
    
    out = []
    for p in parts:
        p = _remove_booktabs_and_rules(p)
        p = p.strip()
        if p and not re.match(r"^\s*$", p):
            out.append(p)
    return out

def _split_cells(row: str) -> List[str]:
    """按 & 拆分列，处理可能的嵌套"""
    # 简单按 & 切分（对于大多数表格足够）
    cells = []
    depth = 0
    current = []
    
    i = 0
    while i < len(row):
        char = row[i]
        
        if char == '{':
            depth += 1
            current.append(char)
        elif char == '}':
            depth -= 1
            current.append(char)
        elif char == '&' and depth == 0:
            cells.append(''.join(current).strip())
            current = []
        else:
            current.append(char)
        i += 1
    
    # 添加最后一个单元格
    if current:
        cells.append(''.join(current).strip())
    
    return cells

def _parse_tabular_align_spec(spec: str) -> int:
    """从对齐规格中解析列数"""
    # 移除竖线
    spec = re.sub(r"\|", "", spec)
    # 将 p{..}/m{..}/b{..} 视为一列
    spec = re.sub(r"[pmb]\{[^}]*\}", "C", spec)
    # 统计列数
    count = sum(1 for ch in spec if ch in ("l", "c", "r", "X", "C"))
    return count

def _extract_tabular_block(latex: str) -> Optional[Tuple[str, int]]:
    """提取表格块和列数"""
    # 匹配 tabular 环境
    pattern = r"\\begin\{(tabularx?|tabular\*|longtable)\}(?:\{[^}]*\})?\{([^}]*)\}(.+?)\\end\{\1\}"
    m = re.search(pattern, latex, flags=re.S)
    
    if m:
        align_spec = m.group(2)
        content = m.group(3)
        expected_cols = _parse_tabular_align_spec(align_spec)
        return content, expected_cols
    
    # 简化匹配
    m2 = re.search(r"\\begin\{tabular\}\{([^}]*)\}(.+?)\\end\{tabular\}", latex, flags=re.S)
    if m2:
        align_spec = m2.group(1)
        content = m2.group(2)
        expected_cols = _parse_tabular_align_spec(align_spec)
        return content, expected_cols
    
    return None

def _extract_multirow(cell: str) -> Tuple[int, str]:
    """提取 multirow 信息"""
    m = _multirow_re.search(cell)
    if not m:
        return 1, cell
    span = int(m.group(1))
    txt = m.group(2)
    return span, txt

def parse_latex_table(latex_content: str, skip_metadata: bool = True) -> Optional[pd.DataFrame]:
    """
    解析 LaTeX 表格为 DataFrame
    
    Args:
        latex_content: LaTeX 表格代码
        skip_metadata: 是否跳过元数据行（标题、说明等），默认 True
    """
    if not isinstance(latex_content, str) or "\\begin{" not in latex_content:
        return None

    src = _strip_comments(latex_content)
    result = _extract_tabular_block(src)
    if not result:
        return None
    
    inner, expected_cols = result
    inner = inner.strip()

    # 按行拆分
    rows_src = _split_rows(inner)
    if not rows_src:
        return None

    # 处理每一行
    grid: List[List[str]] = []
    metadata_rows: List[str] = []  # 保存元数据行（可选）
    active_multirow: dict = {}

    for raw in rows_src:
        cells = _split_cells(raw)
        
        # 检查是否为元数据行（整行跨列）
        if skip_metadata and _is_metadata_row(cells, expected_cols):
            if cells and cells[0].strip():
                metadata_text = _unescape_latex_text(cells[0])
                metadata_rows.append(metadata_text)
            continue
        
        # 检查是否为占位行（大部分为空）
        if skip_metadata and _row_is_mostly_empty(cells):
            continue
        
        expanded: List[str] = []
        
        for c in cells:
            c = _remove_booktabs_and_rules(c)
            # 处理 multirow
            rowspan, c2 = _extract_multirow(c)
            # 处理 multicolumn
            colspan, c3, _ = _expand_multicolumn(c2)
            # 清理文本
            txt = _unescape_latex_text(c3)
            
            # 填充列
            expanded.extend([txt] * max(1, colspan))
            
            # 记录 multirow
            if rowspan > 1:
                col_idx = len(expanded) - 1
                active_multirow[col_idx] = max(active_multirow.get(col_idx, 0), rowspan - 1)

        # 如果整行都为空，跳过
        if skip_metadata and all(not c.strip() for c in expanded):
            continue

        # 补齐或截断列数
        if expected_cols > 0:
            if len(expanded) < expected_cols:
                expanded += [""] * (expected_cols - len(expanded))
            elif len(expanded) > expected_cols:
                expanded = expanded[:expected_cols]

        grid.append(expanded)

        # 处理 multirow 的后续行
        if active_multirow:
            for col_idx in list(active_multirow.keys()):
                active_multirow[col_idx] -= 1
                if active_multirow[col_idx] <= 0:
                    del active_multirow[col_idx]

    # 统一列数
    if not grid:
        return None
    
    max_cols = max(len(r) for r in grid)
    grid = [row + [""] * (max_cols - len(row)) for row in grid]

    # 创建 DataFrame（不自动识别表头，让数据更准确）
    df = pd.DataFrame(grid)
    
    # 去掉全空列/行
    df = df.dropna(how="all").dropna(axis=1, how="all")
    df = df.fillna("")

    return df if not df.empty else None

# -------- 导出函数 --------
def latex_to_excel(latex_content: str) -> str:
    """将LaTeX表格转换为Excel文件的base64编码"""
    df = parse_latex_table(latex_content)
    if df is None:
        raise ValueError("无法解析LaTeX表格")
    
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Sheet1', index=False, header=False)
    excel_data = output.getvalue()
    return base64.b64encode(excel_data).decode('utf-8')

def latex_to_markdown(latex_content: str) -> str:
    """将LaTeX表格转换为Markdown格式"""
    df = parse_latex_table(latex_content)
    if df is None:
        raise ValueError("无法解析LaTeX表格")
    
    # 手动生成 Markdown
    rows = df.values.tolist()
    if not rows:
        raise ValueError("表格为空")
    
    # 使用第一行作为表头
    header = rows[0]
    data_rows = rows[1:] if len(rows) > 1 else []
    
    md_lines = []
    md_lines.append("| " + " | ".join(str(cell) for cell in header) + " |")
    md_lines.append("| " + " | ".join(["---"] * len(header)) + " |")
    
    for row in data_rows:
        md_lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    
    return "\n".join(md_lines)

def latex_to_html(latex_content: str) -> str:
    """将LaTeX表格转换为HTML格式"""
    df = parse_latex_table(latex_content)
    if df is None:
        raise ValueError("无法解析LaTeX表格")

    html_table = df.to_html(index=False, header=False, classes='table table-striped', escape=False)
    
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>表格导出</title>
<style>
body {{
  font-family: Arial, sans-serif;
  margin: 20px;
  background-color: #f5f5f5;
}}
.container {{
  max-width: 1200px;
  margin: 0 auto;
  background-color: #fff;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}}
.table {{
  width: 100%;
  border-collapse: collapse;
  margin-top: 20px;
}}
.table th, .table td {{
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}}
.table tbody tr:first-child {{
  background-color: #f8f9fa;
  font-weight: bold;
}}
.table-striped tbody tr:nth-of-type(even) {{
  background-color: rgba(0,0,0,.04);
}}
h1 {{
  color: #333;
  border-bottom: 2px solid #007bff;
  padding-bottom: 10px;
}}
</style>
</head>
<body>
  <div class="container">
    <h1>导出的表格</h1>
    {html_table}
  </div>
</body>
</html>"""
    return full_html.strip()


# 测试代码
if __name__ == "__main__":
    # 测试1: 简单表格
    test_latex1 = r"""\begin{tabular}{ll}
\textbf{\small black skirt} & \$15 \\
\textbf{\small pair of shoes} & \$24 \\
\textbf{\small yellow dress} & \$38 \\
\textbf{\small purple dress} & \$35
\end{tabular}"""
    
    print("=" * 50)
    print("测试1: 简单表格")
    print("=" * 50)
    df1 = parse_latex_table(test_latex1)
    if df1 is not None:
        print(df1)
    
    # 测试2: 带元数据的表格
    test_latex2 = r"""\begin{tabular}{|l|l|l|l|l|l|l|l|l|l|}
\multicolumn{10}{l}{\textbf{John Makdessi}} \\
\multicolumn{10}{l}{ }\\
\multicolumn{10}{l}{\textbf{Section Title}: Mixed martial arts record}\\
\multicolumn{10}{l}{\textbf{Table Section Text}: \emph{None}}\\
\hline
Record & Opponent & Method & Event & Date & Round & Time & Location & Notes & Year \\
\hline
Win & Joe Smith & KO & UFC 200 & 2020-01-15 & 1 & 2:34 & Las Vegas & Title Fight & 2020 \\
Loss & Mike Jones & Decision & UFC 199 & 2019-12-10 & 3 & 5:00 & New York & - & 2019 \\
\hline
\end{tabular}"""
    
    print("\n" + "=" * 50)
    print("测试2: 带元数据的表格（自动跳过元数据行）")
    print("=" * 50)
    df2 = parse_latex_table(test_latex2)
    if df2 is not None:
        print(df2)
    
    # 测试3: 复杂表头（多行表头 + 空占位符）
    test_latex3 = r"""\begin{tabular}{c|ccc}
\multicolumn{1}{c}{} & \multicolumn{3}{c}{\textbf{\texttt{llava-cot}}} \\
\multicolumn{1}{c}{} & \textbf{(100K)} & \textbf{(260K)} & \textbf{(200K)} \\
\toprule
\midrule
\textbf{Word} & \textbf{llava-cot} & \textbf{Mulberry} & \textbf{Vision-R1-cold} \\
\midrule
``Wait'' & 2,300 & 1,122 & 585,719 \\
``Hmm'' & 1 & 0 & 75,853 \\
``Mistake'' & 183 & 8,784 & 26,697 \\
``Alternatively'' & 251 & 68 & 188,187 \\
``Check'' & 8,332 & 26,421 & 100,148 \\
\bottomrule
\end{tabular}"""
    
    print("\n" + "=" * 50)
    print("测试3: 复杂表头（多行 + 空占位符）")
    print("=" * 50)
    df3 = parse_latex_table(test_latex3)
    if df3 is not None:
        print(df3)
        print("\n生成的 Markdown：")
        print(latex_to_markdown(test_latex3))