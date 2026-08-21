from pathlib import Path

print("="*50)
print("📂 Path 基础操作演示")
print("="*50)

current=Path.cwd()
home=Path.home()

print(f"当前目录: {current}")
print(f"用户主目录: {home}")

config_path=current / "config" / "settings.json"
print(f"配置文件路径: {config_path}")

print(f"文件名: {config_path.name}")
print(f"文件名(无后缀): {config_path.stem}")
print(f"后缀: {config_path.suffix}")
print(f"父目录: {config_path.parent}")
print(f"绝对路径: {config_path.resolve()}")

new_dir=current / "text_output"
new_dir.mkdir(exist_ok=True)
print(f"\n创建目录: {new_dir}")

test_file=new_dir / "hello.txt"
test_file.write_text("Hello from Pathlib!",encoding="utf-8")
print(f"写入文件: {test_file}")

content=test_file.read_text(encoding="utf-8")
print(f"读取内容: {content}")

print(f"\n目录 '{current.name}' 下的文件:")
for item in current.iterdir():
    if item.is_file():
        print(f"  📄 {item.name}")
    elif item.is_dir():
        print(f"  📁 {item.name}/")

print("\n"+"="*50)
print("📊 实战：统计 Python 文件行数")
print("="*50)

def analyze_python_files(directory="."):

    dir_path=Path(directory).resolve()

    if not dir_path.exists():
        print(f"❌ 目录不存在: {directory}")
        return

    if not dir_path.is_dir():
        print(f"❌ 不是目录: {directory}")
        return

    print(f"📁 分析目录: {dir_path}")

    total_files=0
    total_lines=0
    total_code_lines=0
    total_comment_lines=0
    total_blank_lines=0

    py_files=list(dir_path.rglob("*.py"))

    if not py_files:
        print("⚠️ 没有找到 .py 文件")
        return

    print(f"\n找到 {len(py_files)} 个 Python 文件:\n")

    for py_file in sorted(py_files):
        total_files +=1

        lines=py_file.read_text(encoding="utf-8").splitlines()
        file_lines=len(lines)

        code_lines=0
        comment_lines=0
        blank_lines=0

        for line in lines:
            stripped=line.strip()

            if not stripped:
                blank_lines+=1
            elif stripped.startswith("#"):
                comment_lines+=1
            else:
                code_lines+=1

        total_lines+=file_lines
        total_code_lines+=code_lines
        total_comment_lines+=comment_lines
        total_blank_lines+=blank_lines

        relative_path=py_file.relative_to(dir_path)
        print(f"  📄 {relative_path}")
        print(f"      总行数: {file_lines:4d} | "
              f"代码：{code_lines:3d} | "
              f"注释：{comment_lines:2d} | "  
              f"空行：{blank_lines:2d}")

    print(f"\n{'='*50}")
    print(f"📊 汇总统计")
    print(f"{'='*50}")
    print(f"文件总数:      {total_files}")
    print(f"总行数:        {total_lines}")
    print(f"代码行数:      {total_code_lines} ({total_code_lines/total_lines*100:.1f}%)")
    print(f"注释行数:      {total_comment_lines} ({total_comment_lines/total_lines*100:.1f}%)")
    print(f"空行数:        {total_blank_lines} ({total_blank_lines/total_lines*100:.1f}%)")

analyze_python_files(".")

import shutil
shutil.rmtree(new_dir,ignore_errors=True)
print(f"\n🧹 已清理测试目录: {new_dir}")