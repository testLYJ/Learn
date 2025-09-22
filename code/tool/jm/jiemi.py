import os
import argparse
import tempfile
import zipfile
import subprocess
import logging
import sys
from pathlib import Path
from tqdm import tqdm
import platform


def get_openssl_path():
    """获取OpenSSL路径，支持打包环境和系统环境"""
    # 优先检查PyInstaller打包环境
    if getattr(sys, 'frozen', False):
        # 尝试从_MEIPASS获取
        meipass_path = os.path.join(sys._MEIPASS, 'openssl.exe')
        if os.path.exists(meipass_path):
            return meipass_path

        # 尝试从程序同目录获取
        exe_dir = os.path.dirname(sys.executable)
        local_path = os.path.join(exe_dir, 'openssl.exe')
        if os.path.exists(local_path):
            return local_path

        # 调试输出
        logging.error(f"打包环境中未找到OpenSSL: {meipass_path} 和 {local_path}")

    # 开发环境或系统已安装OpenSSL
    try:
        # 根据操作系统选择查找命令
        if platform.system() == 'Windows':
            result = subprocess.run(['where', 'openssl'], capture_output=True, text=True)
        else:
            result = subprocess.run(['which', 'openssl'], capture_output=True, text=True)

        if result.returncode == 0 and result.stdout:
            return result.stdout.strip()
    except:
        pass

    # 最后尝试命令名直接调用
    return 'openssl'


def setup_logging():
    """配置日志系统，增强调试信息"""
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)  # 记录更多调试信息

    if not logger.handlers:
        file_handler = logging.FileHandler("csv_decryptor.log", encoding="utf-8")
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.encoding = "utf-8"

        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        stream_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
        logger.debug("日志系统初始化完成")


def decrypt_encrypted_file(encrypted_path, password):
    """
    解密加密文件并保存到同级目录的decrypt文件夹
    确保解密后的文件扩展名为.csv
    """
    try:
        # 检查文件存在性
        abs_path = os.path.abspath(encrypted_path)
        logging.debug(f"处理文件: {abs_path}")
        if not os.path.exists(abs_path):
            logging.error(f"文件不存在: {abs_path}")
            return False

        # 验证文件后缀
        if not abs_path.lower().endswith('.zip'):
            logging.error(f"不是加密文件: {abs_path} (预期后缀为.zip)")
            return False

        # 构建解密目标路径
        encrypted_dir = os.path.dirname(abs_path)
        encrypted_name = os.path.basename(abs_path)
        base_name = os.path.splitext(encrypted_name)[0]

        # 创建解密目标目录
        decrypt_dir = os.path.join(encrypted_dir, "decrypt")
        os.makedirs(decrypt_dir, exist_ok=True)

        # 生成解密后的文件路径，确保扩展名为.csv
        decrypted_path = os.path.join(decrypt_dir, f"{base_name}.csv")

        # 获取并验证OpenSSL路径
        openssl_path = get_openssl_path()
        if not (openssl_path == 'openssl' or os.path.exists(openssl_path)):
            logging.error(f"OpenSSL路径无效: {openssl_path}")
            return False

        # 执行解密命令
        logging.debug(f"调用OpenSSL: {openssl_path}")
        result = subprocess.run([openssl_path, "enc", "-aes-256-cbc", "-d", "-salt", "-pbkdf2", "-pass", f"pass:{password}", "-in", abs_path, "-out", decrypted_path], capture_output=True, text=True)  # 捕获输出用于调试

        # 检查执行结果
        if result.returncode != 0:
            logging.error(f"解密失败: {abs_path}")
            logging.error(f"返回码: {result.returncode}")
            logging.error(f"标准输出: {result.stdout}")
            logging.error(f"标准错误: {result.stderr}")
            return False

        logging.info(f"成功解密: {abs_path} -> {decrypted_path}")
        return True

    except Exception as e:
        logging.error(f"处理文件 {abs_path} 时发生异常", exc_info=True)
        return False


def process_directory(input_dir, recursive=False, password=None):
    """处理目录函数，增加输入验证"""
    if not os.path.exists(input_dir):
        logging.error(f"目录不存在: {input_dir}")
        return 0, 0

    if not os.path.isdir(input_dir):
        logging.error(f"不是目录: {input_dir}")
        return 0, 0

    # 获取加密文件（.zip后缀）
    if recursive:
        encrypted_files = list(Path(input_dir).rglob('*.zip'))
    else:
        encrypted_files = list(Path(input_dir).glob('*.zip'))

    if not encrypted_files:
        logging.warning(f"在 {input_dir} 中未找到加密文件")
        return 0, 0

    logging.info(f"找到 {len(encrypted_files)} 个加密文件")

    # 处理每个文件
    success_count = 0
    fail_count = 0
    for encrypted_file in tqdm(encrypted_files, desc="解密进度"):
        encrypted_path = str(encrypted_file)
        if decrypt_encrypted_file(encrypted_path, password):
            success_count += 1
        else:
            fail_count += 1

    logging.info(f"处理完成: 成功 {success_count} 个, 失败 {fail_count} 个")
    return success_count, fail_count


def main():
    """主函数，包含完整的初始化和参数处理"""
    setup_logging()
    logging.info("解密程序启动")
    logging.info(f"Python版本: {sys.version}")
    logging.info(f"操作系统: {platform.system()} {platform.release()}")

    parser = argparse.ArgumentParser(description='解密加密的CSV文件')
    parser.add_argument('-i', '--input', required=True, help='输入加密文件或文件夹路径')
    parser.add_argument('-r', '--recursive', action='store_true', help='递归处理子目录中的加密文件')
    parser.add_argument('-p', '--password', required=False, help='解密密钥')  # 修改为非必需参数

    args = parser.parse_args()

    # 处理解密密码（强制要求提供）
    password = args.password or input("请输入加密密钥: ").strip()
    if not password:
        password = "vKfJ2LVkhbn6r2YZfUe8MrLNaa4NPyEQ"  # 简化的默认密钥

    # 检查OpenSSL可用性
    openssl_path = get_openssl_path()
    if openssl_path == 'openssl':
        logging.warning("未明确找到OpenSSL路径，尝试使用系统路径")
    else:
        logging.info(f"使用OpenSSL路径: {openssl_path}")

    try:
        # 测试OpenSSL是否可用
        subprocess.run([openssl_path, "version"], capture_output=True, text=True)
    except Exception as e:
        logging.error(f"OpenSSL不可用: {str(e)}")
        return

    # 执行解密操作
    logging.info(f"开始解密: 输入路径={args.input}, 递归={args.recursive}")
    if os.path.isfile(args.input):
        if args.input.lower().endswith('.zip'):
            decrypt_encrypted_file(args.input, password)
        else:
            logging.error(f"不是加密文件: {args.input} (预期后缀为.zip)")
    elif os.path.isdir(args.input):
        process_directory(args.input, args.recursive, password)
    else:
        logging.error(f"路径不存在: {args.input}")


if __name__ == "__main__":
    main()
