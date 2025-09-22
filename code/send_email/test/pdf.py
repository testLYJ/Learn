from PyPDF2 import PdfReader, PdfWriter

def crop_pdf(input_pdf_path, output_pdf_path, top= 10, bottom = 460, left = 0, right = 0):
    # 打开输入的 PDF 文件
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    for page in reader.pages:
        # 获取页面的原始尺寸
        original_width = float(page.mediabox.upper_right[0])
        original_height = float(page.mediabox.upper_right[1])

        # 计算裁剪后的尺寸
        crop_width = original_width
        crop_height = original_height - original_height/2

        # 设置裁剪框
        page.mediabox.lower_left = (0, original_height/2)
        page.mediabox.upper_right = (crop_width, original_height)

        # 将裁剪后的页面添加到新的 PDF
        writer.add_page(page)

    # 保存裁剪后的 PDF 文件
    with open(output_pdf_path, "wb") as output_file:
        writer.write(output_file)

# 使用示例
input_pdf = "Gross Sales Comparision Dashboard.pdf"  # 输入的 PDF 文件路径
output_pdf = "a4_swapped_example.pdf"
crop_pdf(input_pdf,output_pdf)
