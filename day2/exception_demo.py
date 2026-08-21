import json
from pathlib import Path

class DataProcessorError(Exception):
    pass

class FileAccessError(DataProcessorError):
    pass

class DataFormatError(DataProcessorError):
    pass

class ValidationError(DataProcessorError):
    def __init__(self,message,field_name=None):
        super().__init__(message)
        self.field_name=field_name

def process_user_data(filepath):

    print(f"\n📂 开始处理文件: {filepath}")

    try:
        path=Path(filepath)

        print("  ⏳ 读取文件...")
        raw_content=path.read_text(encoding="utf-8")

    except FileNotFoundError:
        # ---- 文件不存在的处理 ----
        print(f"  ❌ 文件不存在: {filepath}")
        print(f"  💡 建议：检查文件路径是否正确")
        raise FileAccessError(f"找不到文件: {filepath}")

    except PermissionError:
        # ---- 权限不足的处理 ----
        print(f"  ❌ 没有权限读取: {filepath}")
        print(f"  💡 建议：检查文件权限设置")
        raise FileAccessError(f"权限不足: {filepath}")

    except UnicodeDecodeError as e:
        # ---- 编码错误的处理 ----
        print(f"  ❌ 文件编码错误: {e}")
        print(f"  💡 建议：尝试用 UTF-8 或 GBK 编码")
        raise DataFormatError(f"文件编码不支持") from e

    else:
        # ---- 没有异常时执行 ----
        print(f"  ✅ 文件读取成功 ({len(raw_content)} 字符)")

        try:
            print("  ⏳ 解析 JSON 数据...")
            data=json.loads(raw_content)

        except json.JSONDecodeError as e:
            print(f"  ❌ JSON 格式错误: {e}")
            print(f"  💡 建议：检查 JSON 格式是否正确")
            raise DataFormatError("数据不是有效的 JSON 格式") from e

        else:
            print(f"  ✅ JSON 解析成功")

            try:
                print("  ⏳ 验证数据...")
                validate_user_data(data)

            except ValidationError as e:
                print(f"  ❌ 数据验证失败: {e}")
                if e.field_name:
                    print(f"  💡 问题字段: {e.field_name}")
                raise

            else:
                print(f"  ✅ 数据验证通过")
                return data
        finally:
            print(f"  🔚 文件处理完成: {filepath}")

def validate_user_data(data):

    if not isinstance(data,dict):
        raise ValidationError("数据必须是字典格式")

    required_fields={
        "name": str,
        "age": int,
        "email": str,
        "active": bool
    }

    for field,field_type in required_fields.items():
        if field not in data:
            raise ValidationError(f"缺少必需字段: {field},field_name=field")

        if not isinstance(data[field],field_type):
            raise ValidationError(
                f"字段 '{field}' 类型错误：期望 {field_type.__name__},"
                f"实际 {type(data[field]).__name__}",
                field_name=field
            )

    if data["age"]<0 or data["age"]>150:
        raise ValidationError(f"年龄超出合理范围: {data['age']}",field_name="age")
    
    if "@" not in data["email"]:
        raise ValidationError(f"邮箱格式无效：{data['email']}",field_name="email")
    
def run_tests():
    test_dir=Path("test_data")
    test_dir.mkdir(exist_ok=True)

    print("\n"+"="*50)
    print("📝 测试1：正常数据")
    print("="*50)

    normal_data={
        "name": "张三",
        "age": 25,
        "email": "zhangsan@example.com",
        "active": True
    }

    normal_file=test_dir / "normal.json"
    normal_file.write_text(json.dumps(normal_data,ensure_ascii=False))

    try:
        result=process_user_data(str(normal_file))
        print(f"  结果: {result}")
    except DataProcessorError as e:
        print(f"  错误: {e}")

    print("\n"+"="*50)
    print("📝 测试2：文件不存在")
    print("="*50)

    try:
        process_user_data("nonexistent.json")
    except FileAccessError as e:
        print(f"  捕获到预期异常: {e}")

    print("\n"+"="*50)
    print("📝 测试3：无效 JSON")
    print("="*50)

    bad_json_file=test_dir / "bad.json"
    bad_json_file.write_text("这不是 JSON 格式的数据")

    try:
        process_user_data(str(bad_json_file))
    except DataFormatError as e:
        print(f"  捕获到预期异常: {e}")
        print(f"  原始异常: {e.__cause__}")

    print("\n"+"="*50)
    print("📝 测试4：数据验证失败（年龄超出范围）")
    print("="*50)

    invalid_data={
        "name": "李四",
        "age": 200,
        "email": "lisi@example.com",
        "active": True
    }

    invalid_file=test_dir / "invalid.json"
    invalid_file.write_text(json.dumps(invalid_data,ensure_ascii=False))

    try:
        process_user_data(str(invalid_file))
    except ValidationError as e:
        print(f"  捕获到预期异常: {e}")
        print(f"  问题字段: {e.field_name}")

    import shutil
    shutil.rmtree(test_dir)
    print(f"\n🧹 已清理测试目录")

if __name__ == "__main__":
    run_tests()
