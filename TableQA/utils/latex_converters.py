import re
import pandas as pd
from io import BytesIO
import base64
from typing import Optional, List, Dict, Any

def parse_latex_table(latex_content: str) -> Optional[pd.DataFrame]:
    """解析LaTeX表格内容为DataFrame"""
    try:
        # 清理LaTeX内容，移除多余的空格和换行
        cleaned = re.sub(r'\s+', ' ', latex_content.strip())
        
        # 提取tabular环境内容
        tabular_pattern = r'\\begin{tabular}.*?{.*?}(.*?)\\end{tabular}'
        match = re.search(tabular_pattern, cleaned, re.DOTALL)
        
        if not match:
            return None
        
        table_content = match.group(1).strip()
        
        # 移除LaTeX命令（toprule, midrule, bottomrule等）
        table_content = re.sub(r'\\(toprule|midrule|bottomrule|hline)', '', table_content)
        table_content = re.sub(r'\\\\', '\n', table_content)  # 替换行分隔符
        
        # 按行分割
        rows = [row.strip() for row in table_content.split('\n') if row.strip()]
        
        # 解析每行，按&分割列
        parsed_rows = []
        for row in rows:
            # 移除LaTeX命令和多余空格
            cleaned_row = re.sub(r'\\[a-zA-Z]+(\{[^}]*\})*', '', row)
            columns = [col.strip() for col in cleaned_row.split('&')]
            if columns and any(col for col in columns):  # 过滤空行
                parsed_rows.append(columns)
        
        if not parsed_rows:
            return None
        
        # 创建DataFrame
        df = pd.DataFrame(parsed_rows[1:] if len(parsed_rows) > 1 else parsed_rows, 
                         columns=parsed_rows[0] if len(parsed_rows) > 1 else None)
        return df
        
    except Exception as e:
        print(f"Error parsing LaTeX table: {e}")
        return None

def latex_to_excel(latex_content: str) -> str:
    """将LaTeX表格转换为Excel文件的base64编码"""
    try:
        df = parse_latex_table(latex_content)
        if df is None:
            raise ValueError("无法解析LaTeX表格")
        
        # 创建Excel文件的字节流
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Sheet1', index=False)
        
        # 获取字节数据并转换为base64
        excel_data = output.getvalue()
        excel_base64 = base64.b64encode(excel_data).decode('utf-8')
        
        return excel_base64
        
    except Exception as e:
        raise ValueError(f"Excel转换失败: {str(e)}")

def latex_to_markdown(latex_content: str) -> str:
    """将LaTeX表格转换为Markdown格式"""
    try:
        df = parse_latex_table(latex_content)
        if df is None:
            raise ValueError("无法解析LaTeX表格")
        
        # 转换为Markdown表格
        markdown_content = df.to_markdown(index=False)
        
        return markdown_content
        
    except Exception as e:
        # 如果pandas转换失败，尝试简单的文本转换
        try:
            # 简单的LaTeX到Markdown转换
            cleaned = re.sub(r'\\begin{tabular}.*?{.*?}', '', latex_content)
            cleaned = re.sub(r'\\end{tabular}', '', cleaned)
            cleaned = re.sub(r'\\(toprule|midrule|bottomrule|hline)', '', cleaned)
            
            rows = [row.strip() for row in cleaned.split('\\\\') if row.strip()]
            
            if not rows:
                raise ValueError("无法解析表格行")
            
            markdown_rows = []
            for i, row in enumerate(rows):
                # 移除LaTeX命令
                cleaned_row = re.sub(r'\\[a-zA-Z]+(\{[^}]*\})*', '', row)
                columns = [col.strip() for col in cleaned_row.split('&')]
                markdown_row = '| ' + ' | '.join(columns) + ' |'
                markdown_rows.append(markdown_row)
                
                # 在第一行后添加分隔行
                if i == 0 and len(columns) > 0:
                    separator = '| ' + ' | '.join(['---'] * len(columns)) + ' |'
                    markdown_rows.append(separator)
            
            return '\n'.join(markdown_rows)
            
        except Exception as inner_e:
            raise ValueError(f"Markdown转换失败: {str(inner_e)}")

def latex_to_html(latex_content: str) -> str:
    """将LaTeX表格转换为HTML格式"""
    try:
        df = parse_latex_table(latex_content)
        if df is None:
            raise ValueError("无法解析LaTeX表格")
        
        # 转换为HTML表格，添加一些基本样式
        html_content = df.to_html(index=False, classes='table table-striped', escape=False)
        
        # 添加完整的HTML结构和样式
        full_html = f"""
<!DOCTYPE html>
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
            background-color: white;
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
        .table th {{
            background-color: #f8f9fa;
            font-weight: bold;
        }}
        .table-striped tbody tr:nth-of-type(odd) {{
            background-color: rgba(0,0,0,.05);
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
        {html_content}
    </div>
</body>
</html>
        """
        
        return full_html.strip()
        
    except Exception as e:
        # 如果pandas转换失败，尝试简单的HTML转换
        try:
            cleaned = re.sub(r'\\begin{tabular}.*?{.*?}', '', latex_content)
            cleaned = re.sub(r'\\end{tabular}', '', cleaned)
            cleaned = re.sub(r'\\(toprule|midrule|bottomrule|hline)', '', cleaned)
            
            rows = [row.strip() for row in cleaned.split('\\\\') if row.strip()]
            
            if not rows:
                raise ValueError("无法解析表格行")
            
            html_rows = []
            for i, row in enumerate(rows):
                cleaned_row = re.sub(r'\\[a-zA-Z]+(\{[^}]*\})*', '', row)
                columns = [col.strip() for col in cleaned_row.split('&')]
                
                if i == 0:  # 表头
                    html_row = '<tr>' + ''.join(f'<th>{col}</th>' for col in columns) + '</tr>'
                else:  # 数据行
                    html_row = '<tr>' + ''.join(f'<td>{col}</td>' for col in columns) + '</tr>'
                html_rows.append(html_row)
            
            table_html = f"""
<table class="table table-striped">
    <thead>
        {html_rows[0] if html_rows else ''}
    </thead>
    <tbody>
        {''.join(html_rows[1:]) if len(html_rows) > 1 else ''}
    </tbody>
</table>
            """
            
            full_html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>表格导出</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .table {{ width: 100%; border-collapse: collapse; }}
        .table th, .table td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        .table th {{ background-color: #f8f9fa; font-weight: bold; }}
        .table-striped tbody tr:nth-of-type(odd) {{ background-color: rgba(0,0,0,.05); }}
    </style>
</head>
<body>
    <h1>导出的表格</h1>
    {table_html}
</body>
</html>
            """
            
            return full_html.strip()
            
        except Exception as inner_e:
            raise ValueError(f"HTML转换失败: {str(inner_e)}")

if __name__ == "__main__":
    # 测试代码
    test_latex = r"""
    \begin{tabular}{ccc}
    \toprule
    姓名 & 年龄 & 城市 \\
    \midrule
    张三 & 25 & 北京 \\
    李四 & 30 & 上海 \\
    王五 & 28 & 广州 \\
    \bottomrule
    \end{tabular}
    """
    
    print("Testing LaTeX converters...")
    
    # 测试Markdown转换
    try:
        md = latex_to_markdown(test_latex)
        print("Markdown 转换成功:")
        print(md)
        print()
    except Exception as e:
        print(f"Markdown 转换失败: {e}")
    
    # 测试HTML转换
    try:
        html = latex_to_html(test_latex)
        print("HTML 转换成功 (前200字符):")
        print(html[:200] + "...")
        print()
    except Exception as e:
        print(f"HTML 转换失败: {e}")
    
    # 测试Excel转换
    try:
        excel_b64 = latex_to_excel(test_latex)
        print(f"Excel 转换成功，base64长度: {len(excel_b64)}")
    except Exception as e:
        print(f"Excel 转换失败: {e}")