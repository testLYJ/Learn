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
        file_handler = logging.FileHandler("csv_encryptor.log", encoding="utf-8")
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.encoding = "utf-8"

        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        stream_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
        logger.debug("日志系统初始化完成")


def encrypt_csv(csv_path, password):
    """增强版加密函数，包含详细的错误处理和调试"""
    try:
        # 检查文件存在性
        abs_path = os.path.abspath(csv_path)
        logging.debug(f"处理文件: {abs_path}")
        if not os.path.exists(abs_path):
            logging.error(f"文件不存在: {abs_path}")
            return False

        # 构建加密文件路径
        csv_dir = os.path.dirname(abs_path)
        csv_name = os.path.basename(abs_path)
        base_name = os.path.splitext(csv_name)[0]
        encrypted_zip_path = os.path.join(csv_dir, f"{base_name}.zip")

        # 获取并验证OpenSSL路径
        openssl_path = get_openssl_path()
        if not (openssl_path == 'openssl' or os.path.exists(openssl_path)):
            logging.error(f"OpenSSL路径无效: {openssl_path}")
            return False

        # 执行加密命令
        logging.debug(f"调用OpenSSL: {openssl_path}")
        result = subprocess.run([openssl_path, "enc", "-aes-256-cbc", "-salt", "-pbkdf2", "-pass", f"pass:{password}", "-in", abs_path, "-out", encrypted_zip_path], capture_output=True, text=True)  # 捕获输出用于调试

        # 检查执行结果
        if result.returncode != 0:
            logging.error(f"加密失败: {csv_path}")
            logging.error(f"返回码: {result.returncode}")
            logging.error(f"标准输出: {result.stdout}")
            logging.error(f"标准错误: {result.stderr}")
            return False

        logging.info(f"成功处理: {csv_path} -> {encrypted_zip_path}")
        return True

    except Exception as e:
        logging.error(f"处理文件 {csv_path} 时发生异常", exc_info=True)
        return False


def process_directory(input_dir, recursive=False, password=None):
    """处理目录函数，增加输入验证"""
    if not os.path.exists(input_dir):
        logging.error(f"目录不存在: {input_dir}")
        return 0, 0

    if not os.path.isdir(input_dir):
        logging.error(f"不是目录: {input_dir}")
        return 0, 0

    # 获取CSV文件
    if recursive:
        csv_files = list(Path(input_dir).rglob('*.csv'))
    else:
        csv_files = list(Path(input_dir).glob('*.csv'))

    if not csv_files:
        logging.warning(f"在 {input_dir} 中未找到CSV文件")
        return 0, 0

    logging.info(f"找到 {len(csv_files)} 个CSV文件")

    # 处理每个文件
    success_count = 0
    fail_count = 0
    for csv_file in tqdm(csv_files, desc="处理进度"):
        csv_path = str(csv_file)
        if encrypt_csv(csv_path, password):
            success_count += 1
        else:
            fail_count += 1

    return success_count, fail_count


def main():
    """主函数，包含完整的初始化和参数处理"""
    setup_logging()
    logging.info("程序启动")
    logging.info(f"Python版本: {sys.version}")
    logging.info(f"操作系统: {platform.system()} {platform.release()}")

    parser = argparse.ArgumentParser(description='压缩并加密CSV文件')
    parser.add_argument('-i', '--input', required=True, help='输入CSV文件或文件夹路径')
    parser.add_argument('-r', '--recursive', action='store_true', help='递归处理子目录')
    parser.add_argument('-p', '--password', required=False, help='加密密钥')

    args = parser.parse_args()

    # 处理加密密码
    password = args.password or input("请输入加密密钥（直接回车使用默认值）: ").strip()
    if not password:
        password = "jppostdfv101!"  # 简化的默认密钥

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

    # 执行加密操作
    logging.info(f"开始处理: 输入路径={args.input}, 递归={args.recursive}")
    success_count = 0
    fail_count = 0

    if os.path.isfile(args.input):
        if args.input.lower().endswith('.csv'):
            if encrypt_csv(args.input, password):
                success_count += 1
            else:
                fail_count += 1
        else:
            logging.error(f"不是CSV文件: {args.input}")
    elif os.path.isdir(args.input):
        success_count, fail_count = process_directory(args.input, args.recursive, password)
    else:
        logging.error(f"路径不存在: {args.input}")

    # 统一在最后输出结果
    logging.info(f"处理完成: 成功 {success_count} 个, 失败 {fail_count} 个")


if __name__ == "__main__":
    main()
